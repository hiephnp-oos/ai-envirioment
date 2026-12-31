"""Replay Excel rejecting the first IsAddin read without needing Windows."""
import sys
import tempfile
from pathlib import Path
from unittest.mock import Mock, PropertyMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import build


class Rejected(Exception):
    def __init__(self, code=-2147418111):
        self.hresult = code
        super().__init__(code, 'Call was rejected by callee.')


class Candidate:
    Name = "EngTools.xlam"
    def __init__(self, errors):
        self.errors = iter(errors)
        self.Close = Mock()
        self.Worksheets = Mock()
        self.Worksheets.return_value.Visible = 2

    @property
    def IsAddin(self):
        error = next(self.errors, None)
        if error:
            raise error
        return True


def compile_diagnostics():
    from types import SimpleNamespace
    project = Mock()
    editor = project.VBE
    editor.ActiveVBProject = project
    pane = editor.ActiveCodePane
    module = pane.CodeModule
    module.Parent.Collection.Parent = project
    module.Parent.Name = 'SheetAudit'
    module.Lines.return_value = '    Set firstChange = pending.Item(1)'
    command = editor.CommandBars.FindControl.return_value
    command.Enabled = True
    pane.GetSelection.return_value = (153, 12, 153, 28)
    try:
        build.compile_project(project)
    except ValueError as exc:
        assert 'still enabled' in str(exc)
    else:
        raise AssertionError('Compile failure ignored')
    command.Execute.assert_called_once()
    module.Lines.assert_called_once_with(153, 1)
    build.status.assert_any_call('VBE selection SheetAudit:153:12 to 153:28')

    def byref(*values):
        if not values:
            raise TypeError('Arguments required')
        for arg, value in zip(values, (152, 5, 152, 22)):
            arg.value = value

    pane.GetSelection.side_effect = byref
    fake = SimpleNamespace(VARIANT=lambda vt, value: SimpleNamespace(value=value))
    with patch.dict(sys.modules, {'pythoncom':SimpleNamespace(VT_BYREF=16384, VT_I4=3),
                                 'win32com':SimpleNamespace(client=fake), 'win32com.client':fake}):
        assert build.selection_coordinates(pane) == (152, 5, 152, 22)
        pane.GetSelection.side_effect = RuntimeError('Selection denied')
        pane.TopLine = 140
        build.report_compile_selection(editor, project)
        build.status.assert_any_call('VBE viewport starts at line 140 (not necessarily the error line)')
        module.Lines.assert_called_once()

    module.Parent.Collection.Parent = Mock()
    pane.GetSelection.reset_mock()
    build.report_compile_selection(editor, project)
    pane.GetSelection.assert_not_called()


def compile_checks():
    project = Mock()
    editor = project.VBE
    command = editor.CommandBars.FindControl.return_value
    build.compile_project(project)
    command.Execute.assert_not_called()
    editor.ActiveVBProject = project
    command.Enabled = False
    build.compile_project(project)
    command.Execute.assert_not_called()
    command.Enabled = True
    try:
        build.compile_project(project)
    except ValueError as exc:
        assert 'still enabled' in str(exc)
    else:
        raise AssertionError('Ignored unsuccessful compile')
    command.Execute.assert_called_once()
    command.Execute.reset_mock()
    command.Execute.side_effect = lambda: setattr(command, 'Enabled', False)
    build.compile_project(project)
    command.Execute.assert_called_once()
    app = Mock()
    app.Visible = False
    book = Candidate([])
    app.Workbooks.Open.return_value = book
    error = Rejected(-2147352567)
    error.excepinfo = (0, None, None, None, 0, -2146788248)
    app.Run.side_effect = error
    try:
        build.smoke(app, Path('EngTools.xlam'))
    except Rejected as exc:
        assert exc is error
        build.status.assert_any_call('EngineSmoke invocation failed (0x800A9C68) before linked chart tests')
    else:
        raise AssertionError('Ignored failed EngineSmoke')
    app.Run.assert_called_once()
    book.Close.assert_called_once_with(False)


def replay():
    app = Mock()
    app.Visible = False
    app.Workbooks.Count = 0
    book = Candidate([Rejected(), Rejected(-2147417846)])
    app.Workbooks.Open.return_value = book
    app.Run.return_value = 'OK'
    with patch.object(build, 'inspection'), patch.object(build.time, 'sleep'):
        with tempfile.TemporaryDirectory() as folder:
            build.smoke(app, Path(folder)/'EngTools.xlam')
    app.Workbooks.Open.assert_called_once()
    assert app.Run.call_count == 6
    book.Close.assert_called_once_with(False)
    assert not app.Visible


def failure_paths():
    # First error is preserved even if both closing the candidate and reading Count fail.
    app = Mock()
    app.Visible = False
    original = Rejected()
    book = Candidate([original])
    book.Close.side_effect = Rejected()
    app.Workbooks.Open.return_value = book
    type(app.Workbooks).Count = PropertyMock(side_effect=Rejected())
    with patch.object(build.time, 'monotonic', side_effect=[0, 0, 46, 46, 52, 52, 58]):
        try:
            with build.cleanup('session', lambda: build.finish_excel(app, True)):
                build.smoke(app, Path('EngTools.xlam'))
        except Rejected as exc:
            assert exc is original
        else:
            raise AssertionError('Lost first COM failure')
    app.Workbooks.Open.assert_called_once()
    app.Run.assert_not_called()
    app.Quit.assert_not_called()
    failed = Mock(side_effect=Rejected(-2147024891))
    try:
        build.excel_read('access denied', failed)
    except Rejected:
        failed.assert_called_once()
    else:
        raise AssertionError('Access denied was ignored')

    app = Mock()
    type(app.Workbooks).Count = PropertyMock(side_effect=[Rejected(), 1])
    with patch.object(build.time, 'sleep'):
        build.finish_excel(app, True)
    app.Quit.assert_not_called()
    app.Workbooks.assert_not_called()
    assert app.Visible is True


if __name__ == '__main__':
    with patch.object(build, 'status'):
        from threading import Event
        warning = Event()
        def observe(line):
            if line.startswith('Still waiting for candidate IsAddin'):
                warning.set()
        with patch.object(build, 'status', side_effect=observe) as log:
            try:
                with build.watch_startup('candidate IsAddin', delay=0.01):
                    assert warning.wait(2), 'No warning during blocked read'
                    raise Rejected()
            except Rejected:
                assert log.call_count == 2
            else:
                raise AssertionError('Blocked read failure lost')
        compile_checks()
        compile_diagnostics()
        replay()
        failure_paths()
    print('Excel COM simulation passed: compile guards, tuple/ByRef diagnostics, EngineSmoke rejection, busy recovery, blocked read warning, timeout, first error, access denied and unrelated workbook')
