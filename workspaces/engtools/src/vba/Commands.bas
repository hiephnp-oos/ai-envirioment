Option Explicit
Private Declare PtrSafe Function GetKeyState Lib "user32" (ByVal keyCode As Long) As Integer
Private lastConfig As Dictionary
Private busy As Boolean
Private ribbonUI As Office.IRibbonUI
Public Sub Loaded(ByVal ui As Office.IRibbonUI)
    Set ribbonUI = ui
End Sub
Public Sub ButtonLabel(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    result = Tr(ctl.Id)
End Sub
Public Sub Enabled(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    result = Not busy
    If ctl.Id = "save" Then result = Not busy And Not lastConfig Is Nothing
End Sub
Public Sub Click(ByVal ctl As Office.IRibbonControl)
    Dispatch ctl.Id
End Sub
Private Function Dialog(ByVal heading As String, ByVal hint As String, ByVal content As String, ByVal editable As Boolean) As String
    Dim f As New RunForm
    f.Caption = heading
    f.Hint.Caption = hint
    PrepareEditor f, content
    f.OptionsBox.Locked = Not editable
    f.Confirm.Caption = Tr("Continue")
    f.Dismiss.Caption = Tr("Cancel")
    f.Dismiss.Cancel = True
    f.Confirm.Default = True
    f.Show vbModal
    If Not f.Accepted Then
        Unload f
        Err.Raise 18
    End If
    Dialog = CStr(f.OptionsBox.Value)
    Unload f
End Function
Public Sub PrepareEditor(ByVal f As RunForm, ByVal content As String)
    content = Replace(Replace(content, vbCrLf, vbLf), vbCr, vbLf)
    With f.OptionsBox
        .MultiLine = True
        .EnterKeyBehavior = True
        .WordWrap = False
        .ScrollBars = 3
        .Value = Replace(content, vbLf, vbCrLf)
        .SelStart = 0
        .SelLength = 0
    End With
End Sub
Private Function Configure(ByRef action As String, ByVal saved As String, ByVal src As Range, ByVal chartData As Dictionary, ByVal manual As Boolean) As Dictionary
    Dim q As New Dictionary, config As Dictionary, hint As String, path As String, c As Long
    q.Add "op", "config"
    q.Add "mode", action
    q.Add "nativeForm", True
    path = PresetPath("_defaults")
    If FS.FileExists(path) Then
        Dim defaultsText As String, stored As Dictionary
        defaultsText = ReadText(path)
        On Error GoTo badDefaults
        Set stored = ValidPreset(defaultsText)
        Require stored("mode") = "settings", Tr("Invalid settings")
        On Error GoTo 0
        q.Add "settings", defaultsText
    End If
    If Len(saved) Then q.Add "saved", saved
    Dim headers As New Collection
    If Not chartData Is Nothing Then
        q.Add "headers", chartData("keys")
        q.Add "selection", chartData
        q.Add "manual", manual
    ElseIf Not src Is Nothing Then
        For c = 1 To src.Columns.Count
            Require VarType(src.Cells(1, c).Value2) = vbString, Tr("Headers must be text.")
            headers.Add HeaderKey(src.Cells(1, c).Value2)
        Next
        q.Add "headers", headers
    End If
    Set config = Answer(q)
    If q.Exists("selection") Then q.Remove "selection"
    action = config("mode")
    If config("direct") Then
        Set Configure = config
        Exit Function
    End If
    If action = "settings" Then
        Dim panel As New SettingsForm
        panel.Populate config("options")
        panel.Show vbModal
        If Not panel.Accepted Then
            Unload panel
            Err.Raise 18
        End If
        q.Add "edit", panel.EditText()
        Unload panel
        Set Configure = Answer(q)
        Exit Function
    End If
    If action = "update" Or (config("primary").Count = 0 And config("more").Count = 0) Then
        Set Configure = config
    Else
        Dim picker As New PickerForm
        picker.Setup q, config, src
        SmokeStep "show-picker"
        picker.Show vbModal
        SmokeStep "picker-returned"
        If Not picker.Accepted Then
            Unload picker
            Err.Raise 18
        End If
        Set Configure = picker.Result
        Unload picker
    End If
    Exit Function
badDefaults:
    Err.Raise vbObjectError + 710, "EngTools", Tr("Settings are invalid. Back up and move this file before retrying: ") & path
End Function
Private Function ChoosePreset() As String
    Dim f As Object, list As String
    For Each f In FS.GetFolder(Home("Presets")).Files
        If f.Name Like "P_*.json" And LCase$(f.Name) <> "p__defaults.json" Then list = list & Mid$(f.Name, 3, Len(f.Name) - 7) & vbCrLf
    Next
    ChoosePreset = InputBox(Tr("Enter a preset name") & vbCrLf & Left$(list, 800))
    If Not Len(ChoosePreset) Then Err.Raise 18
End Function
Private Sub Dispatch(ByVal action As String)
    Dim sourceBook As Workbook, src As Range, selectionSet As Object, src2 As Range, resultBook As Workbook
    Dim q As New Dictionary, config As Dictionary, options As Dictionary, result As Dictionary, files As New Collection
    Dim saved As String, label As String, text As String, folder As String, measure As String, desc As String
    Dim code As Long, origin As String, oldScreen As Boolean, oldEvents As Boolean, oldCancel As Long, acquired As Boolean
    Dim visible As Boolean, flag As Variant, item As Variant, info As String, srcName As String, logPath As String
    Dim chartData As Dictionary, manual As Boolean, tablesOnly As Boolean, traceCap As Boolean
    If busy Then Exit Sub
    manual = GetKeyState(vbKeyShift) < 0
    busy = True
    On Error GoTo failed
    RunID = Format$(Now, "yyyymmddhhnnss") & "-" & CStr(CLng(Timer * 100))
    If action = "capability" Then
        traceCap = True
        tablesOnly = GetKeyState(vbKeyControl) < 0
        BeginCapTrace
        SmokeStep "start-engine"
    End If
    Set sourceBook = Application.ActiveWorkbook
    If Not sourceBook Is Nothing Then
        If TypeName(Application.Selection) = "Range" Then Set src = Application.Selection
        Set selectionSet = Application.ActiveWindow.SelectedSheets
    End If
    If action = "help" Then
        logPath = Home("Logs") & "EngTools-" & Format$(Date, "yyyymmdd") & ".jsonl"
        If FS.FileExists(logPath) Then info = Right$(ReadText(logPath), 3000)
        text = Dialog(Tr("EngTools"), Tr("EngTools 1.0 - copy only sanitized diagnostics when reporting a problem."), Tr("guide") & vbCrLf & Home("Presets") & vbCrLf & Home("Logs") & vbCrLf & info, False)
        GoTo cleanup
    End If
    If action Like "T##" Then
        OpenTemplate action, src
        GoTo cleanup
    End If
    StartEngine
    Select Case action
    Case "samples"
        Require Not sourceBook Is Nothing, Tr("Open a source workbook.")
        Require TypeName(Application.ActiveSheet) = "Worksheet", Tr("Choose a data workbook.")
        Dim samplePanel As New SampleForm, sampleCode As String, seedValue As Long, sampleAnchor As Worksheet
        Set sampleAnchor = Application.ActiveSheet
        samplePanel.Show vbModal
        If Not samplePanel.Accepted Then
            Unload samplePanel
            Err.Raise 18
        End If
        sampleCode = samplePanel.Kind
        seedValue = samplePanel.Seed
        Unload samplePanel
        MakeSample sampleAnchor, sampleCode, seedValue
        GoTo cleanup
    Case "spc"
        Require Not sourceBook Is Nothing, Tr("Open a source workbook.")
        If Not manual Then
            If LiveDialog(src) Then GoTo cleanup
            manual = True
            Set sourceBook = src.Parent.Parent
        End If
    Case "rangePdf", "rangeCsv"
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        Require src.Areas.Count = 1, Tr("Select a single rectangular range.")
        Dim singleSheet As New Collection
        singleSheet.Add src.Parent
        BatchExport singleSheet, action = "rangePdf", src
        GoTo cleanup
    Case "pdf", "csv"
        Require Not sourceBook Is Nothing, Tr("Open a source workbook.")
        BatchExport selectionSet, action = "pdf"
        GoTo cleanup
    Case "save"
        label = InputBox(Tr("Enter a preset name"))
        Require LCase$(label) <> "_defaults", Tr("Use a different preset name.")
        If Len(label) Then SaveConfig label, lastConfig
        GoTo cleanup
    Case "newrun"
        Select Case MsgBox(Tr("Yes for Inspection Summary, No for Clean Data."), vbYesNoCancel)
        Case vbYes: action = "inspect"
        Case vbNo: action = "clean"
        Case Else: GoTo cleanup
        End Select
    Case "preset"
        label = ChoosePreset()
        Require LCase$(label) <> "_defaults", Tr("Use a different preset name.")
        saved = ReadText(PresetPath(label))
        action = ValidPreset(saved)("mode")
        Require action <> "settings", Tr("Invalid preset schema")
    End Select
    Select Case action
    Case "design", "workflow", "settings", "combine", "combineOpen"
        Set src = Nothing
    Case Else
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        SmokeStep "validate-selection"
        Set src = Selected(src)
        If action = "capability" Or action = "spc" Or action = "dashboard" Then
            Require src.Rows.Count < src.Parent.Rows.Count And src.Columns.Count < src.Parent.Columns.Count, Tr("Select the data rectangle only, without entire columns or rows.")
        End If
    End Select
    If action = "update" Then
        Set src2 = PickSecond()
        Dim oldBook As Workbook, frozen As Worksheet, history As Range, firstRow As Long
        Set oldBook = src2.Parent.Parent
        Set frozen = oldBook.Worksheets(Tr("Frozen"))
        saved = frozen.Range("A2").Value2
        Require ValidPreset(saved)("mode") = "update", Tr("Select a frozen EngTools report.")
        Set src2 = oldBook.Worksheets(Tr("Baseline")).Range("A1").Resize(CLng(frozen.Range("B2").Value2) + 1, src.Columns.Count)
        Set history = oldBook.Worksheets(Tr("History")).Range("A1").Resize(CLng(frozen.Range("C2").Value2) + 1, src.Columns.Count)
        firstRow = CLng(frozen.Range("D2").Value2)
    End If
    If Not src Is Nothing Then
        srcName = sourceBook.Name & " / " & src.Parent.Name & "!" & src.Address
        flag = src.EntireRow.Hidden
        If IsNull(flag) Or flag Then
            Select Case MsgBox(Tr("Hidden rows detected. Yes includes all, No selects visible rows only."), vbYesNoCancel)
            Case vbNo: visible = True
            Case vbCancel: GoTo cleanup
            End Select
        End If
        srcName = srcName & IIf(visible, Tr(" visible only"), Tr(" all rows"))
        If Len(saved) = 0 Then
            Select Case action
            Case "spc", "dashboard", "capability", "pareto", "gage"
                SmokeStep "capture"
                Set chartData = ChartSelection(src, visible, action)
            End Select
        End If
    End If
    SmokeStep "configure"
    Set config = Configure(action, saved, src, chartData, manual)
    Set options = config("options")
    If action = "settings" Then
        SaveConfig "_defaults", config
        GoTo cleanup
    End If
    q.Add "op", "run"
    q.Add "mode", action
    q.Add "name", label
    q.Add "options", options
    If Not src Is Nothing Then
        If chartData Is Nothing Then
            If options.Exists("measure") Then measure = options("measure")
            Set chartData = Capture(src, visible, measure)
        End If
        q.Add "a", chartData
        q.Add "source", srcName
    End If
    Select Case action
    Case "update"
        Dim baseData As Dictionary, oldData As Dictionary
        Set baseData = Capture(src2, False, measure)
        baseData.Remove "ids"
        baseData.Add "first", firstRow - 1
        Set oldData = Capture(history, False, measure)
        q.Add "b", baseData
        q.Add "history", oldData
    Case "compare", "merge", "bom"
        Set src2 = PickSecond()
        q.Add "b", Capture(src2, False, measure)
    Case "combineOpen"
        Dim selectedSheet As Worksheet, selectedData As Dictionary, sourceArea As Range
        Require Not sourceBook Is Nothing, Tr("Select the sheets to combine first.")
        For Each selectedSheet In selectionSet
            If selectedSheet.ListObjects.Count = 1 Then
                Set sourceArea = Selected(selectedSheet.ListObjects(1).Range)
            Else
                Set sourceArea = selectedSheet.UsedRange
                Require sourceArea.CountLarge > 1 And sourceArea.CountLarge <= 3000000, Tr("Check selected sheet bounds.")
                If MsgBox(selectedSheet.Name & " " & sourceArea.Address & vbCrLf & Tr("Confirm this rectangle includes one header row."), vbOKCancel) <> vbOK Then Err.Raise 18
            End If
            Set selectedData = Capture(sourceArea, False, "")
            selectedData.Add "name", selectedSheet.Name
            files.Add selectedData
        Next
        q.Add "files", files
    Case "combine", "workflow"
        If action = "workflow" Then
            q.Add "saved", ReadText(PresetPath(options("preset")))
            For Each item In Split(options("steps"), "|")
                Audit "workflow", "validate-" & item, 0, 0
            Next
        End If
        Intake FS.GetFolder(PickFolder()), options("recursive") = "yes", files
        q.Add "files", files
    End Select
    If tablesOnly Then q.Add "tablesOnly", True
    SmokeStep "calculate"
    Set result = Answer(q)
    SmokeStep "calculated"
    If action <> "update" Then Set lastConfig = config
    Select Case action
    Case "spc", "capability", "dashboard", "pareto", "design", "gage", "fish", "oee", "tolerance", "convert", "spec"
        ' These actions generate a new workbook and do not write files.
    Case "update"
        If MsgBox(srcName & vbCrLf & result("preview"), vbOKCancel Or vbInformation, Tr("Chart review")) <> vbOK Then Err.Raise 18
    Case Else
        text = Dialog(Tr("Preview"), Tr("Review proposed output. Continue to generate or Cancel to keep only the validated configuration."), srcName & vbCrLf & result("preview"), False)
    End Select
    If action = "split" Then
        If options("files") = "yes" Then folder = PickFolder()
    End If
    If action = "workflow" Then
        If InStr(options("steps"), "pdf") Then folder = PickFolder()
    End If
    oldScreen = Application.ScreenUpdating
    oldEvents = Application.EnableEvents
    oldCancel = Application.EnableCancelKey
    acquired = True
    Application.EnableCancelKey = xlErrorHandler
    Application.ScreenUpdating = False
    Application.EnableEvents = False
    SmokeStep "create-workbook"
    Set resultBook = Application.Workbooks.Add(xlWBATWorksheet)
    If tablesOnly Then SmokeStep "tables-only"
    Render result, resultBook, folder, tablesOnly
    SmokeStep "rendered"
    If action = "workflow" Then
        If Len(folder) Then resultBook.ExportAsFixedFormat xlTypePDF, FreeFileName(folder, "EngTools_" & RunID, ".pdf")
        For Each item In Split(options("steps"), "|")
            Audit "workflow", item, 0, files.Count
        Next
    End If
    Audit action, "complete", 0, result("sheets").Count
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    desc = Err.Description
cleanup:
    On Error Resume Next
    If code <> 0 And Not resultBook Is Nothing Then resultBook.Close False
    SmokeStep "restore-excel"
    If acquired Then
        Application.EnableEvents = oldEvents
        Application.ScreenUpdating = oldScreen
        Application.EnableCancelKey = oldCancel
    End If
    SmokeStep "release-engine"
    StopEngine
    SmokeStep "ribbon"
    busy = False
    If Not ribbonUI Is Nothing Then ribbonUI.Invalidate
    On Error GoTo 0
    If traceCap Then EndCapTrace code
    If code <> 0 Then Audit action, "exit", code, 0
    If code <> 0 And code <> 18 Then MsgBox origin & vbCrLf & desc, vbExclamation, Tr("EngTools")
End Sub
