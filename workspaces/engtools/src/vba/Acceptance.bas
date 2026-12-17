Option Explicit
Private tracePath As String
Public Sub SmokeStep(ByVal stepCode As String)
    If Len(tracePath) = 0 Then Exit Sub
    ' Diagnostic writes must never replace a report error.
    On Error GoTo unavailable
    WriteText tracePath, stepCode & vbLf, False, True
    Exit Sub
unavailable:
    tracePath = vbNullString
End Sub
' Called only from the owned Windows build instance.
Public Function InspectionSmoke(ByVal sourceName As String, ByVal destination As String) As String
    Dim area As Range, report As Workbook, req As New Dictionary, options As New Dictionary
    Dim answerData As Dictionary, code As Long, reason As String, origin As String
    On Error GoTo failed
    tracePath = vbNullString
    If FS.GetParentFolderName(destination) = ThisWorkbook.Path Then
        Select Case FS.GetFileName(destination)
            Case "dot.xlsx", "comma.xlsx"
                Dim traceFile As String
                traceFile = Left$(destination, Len(destination) - 5) & ".steps"
                If FS.FileExists(traceFile) Then tracePath = traceFile
        End Select
    End If
    SmokeStep "start-engine"
    StartEngine
    SmokeStep "select-sample"
    Set area = Application.Workbooks(sourceName).Worksheets(1).Range("A1:H6")
    req.Add "op", "run"
    req.Add "mode", "inspect"
    req.Add "options", options
    SmokeStep "capture-range"
    req.Add "a", Capture(area, False, "Measurement")
    SmokeStep "calculate"
    Set answerData = Answer(req)
    SmokeStep "create-report"
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    SmokeStep "render"
    Render answerData, report, ""
    Require Not FS.FileExists(destination), Tr("Output file already exists")
    SmokeStep "save-xlsx"
    report.SaveAs destination, xlOpenXMLWorkbook
    SmokeStep "saved"
    InspectionSmoke = "OK"
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    reason = Err.Description
cleanup:
    On Error Resume Next
    SmokeStep "close-report"
    If Not report Is Nothing Then report.Close False
    SmokeStep "release-engine"
    StopEngine
    tracePath = vbNullString
    On Error GoTo 0
    If code <> 0 Then InspectionSmoke = origin & " " & CStr(code) & " " & reason
End Function

' Owned build process only. No user presets or modal UI.
Public Function FormSmoke() As String
    Dim panel As SettingsForm, editor As RunForm, q As New Dictionary
    Dim data As Dictionary, checkData As Dictionary, k As Variant
    On Error GoTo failed
    StartEngine
    q.Add "op", "config"
    q.Add "nativeForm", True
    q.Add "mode", "settings"
    Set data = Answer(q)
    Set panel = New SettingsForm
    Load panel
    panel.Populate data("options")
    q.Add "edit", panel.EditText()
    Set checkData = Answer(q)
    If checkData("options").Count <> 15 Then Err.Raise 5, , "Settings count"
    For Each k In data("options").Keys
        If checkData("options")(k) <> data("options")(k) Then Err.Raise 5, , "Settings: " & k
    Next
    q.Remove "edit"
    q("mode") = "capability"
    Set data = Answer(q)
    Set editor = New RunForm
    Load editor
    PrepareEditor editor, CStr(data("edit"))
    If Not editor.OptionsBox.MultiLine Then Err.Raise 5, , "Multiline disabled"
    If InStr(CStr(editor.OptionsBox.Value), vbLf) = 0 Then Err.Raise 5, , "Missing line breaks"
    q.Add "edit", CStr(editor.OptionsBox.Value)
    Set checkData = Answer(q)
    If checkData("edit") <> data("edit") Then Err.Raise 5, , "Configuration round trip"
    FormSmoke = "OK"
    GoTo cleanup
failed:
    FormSmoke = CStr(Err.Number) & " " & Err.Description
cleanup:
    On Error Resume Next
    If Not panel Is Nothing Then Unload panel
    If Not editor Is Nothing Then Unload editor
    StopEngine
    On Error GoTo 0
End Function

Public Function AnalysisSmoke() As String
    Dim inputBook As Workbook, report As Workbook, sample As Variant
    Dim matrix(1 To 31, 1 To 2) As Variant, i As Long, data As Dictionary
    Dim req As New Dictionary, opts As New Dictionary, stepName As String
    On Error GoTo failed
    stepName = "start"
    StartEngine
    sample = Array(100, 101, 99, 100, 102, 100, 99, 101, 100, 98, 101, 100, 99, 100, 101, 102, 99, 100, 101, 100, 98, 100, 101, 99, 100, 101, 100, 99, 100, 110)
    matrix(1, 1) = "Sequence"
    matrix(1, 2) = "Measurement"
    For i = 1 To 30
        matrix(i + 1, 1) = i
        matrix(i + 1, 2) = sample(i - 1)
    Next
    stepName = "capture"
    Set inputBook = Application.Workbooks.Add(xlWBATWorksheet)
    inputBook.Worksheets(1).Range("A1:B31").Value2 = matrix
    opts.Add "order", "Sequence"
    req.Add "mode", "spc"
    req.Add "op", "run"
    req.Add "options", opts
    req.Add "a", Capture(inputBook.Worksheets(1).Range("A1:B31"), False, "Measurement")
    stepName = "picker"
    Dim picker As PickerForm, pickerReq As New Dictionary, chosen As Dictionary
    pickerReq.Add "op", "config"
    pickerReq.Add "nativeForm", True
    pickerReq.Add "mode", "spc"
    pickerReq.Add "headers", req("a")("keys")
    Set chosen = Answer(pickerReq)
    Set picker = New PickerForm
    Load picker
    picker.Setup pickerReq, chosen, inputBook.Worksheets(1).Range("A1:B31")
    Set chosen = picker.Resolve()
    If chosen("options")("order") <> "Sequence" Then Err.Raise 5, , "Picker order"
    req.Remove "options"
    req.Add "options", chosen("options")
    stepName = "calculate"
    Set data = Answer(req)
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    stepName = "render"
    Render data, report, ""
    stepName = "verify"
    With report.Worksheets("Control")
        If report.Worksheets("Charts").ChartObjects.Count <> 2 Then Err.Raise 5, , "Control chart count"
        If CStr(.Range("J31").Value2) <> "1" Then Err.Raise 5, , "Rule 1 at sample 30"
    End With
    If report.Worksheets("Dashboard").ChartObjects.Count <> 1 Then Err.Raise 5, , "Dashboard chart count"
    AnalysisSmoke = "OK"
    GoTo cleanup
failed:
    AnalysisSmoke = stepName & " " & CStr(Err.Number) & " " & Err.Description
cleanup:
    On Error Resume Next
    If Not report Is Nothing Then report.Close False
    If Not picker Is Nothing Then Unload picker
    If Not inputBook Is Nothing Then inputBook.Close False
    StopEngine
    On Error GoTo 0
End Function
