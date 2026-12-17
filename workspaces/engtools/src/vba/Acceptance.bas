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
