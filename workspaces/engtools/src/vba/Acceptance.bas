Option Explicit
' Called only from the owned Windows build instance.
Public Function InspectionSmoke(ByVal sourceName As String, ByVal destination As String) As String
    Dim area As Range, report As Workbook, req As New Dictionary, options As New Dictionary
    Dim answerData As Dictionary, code As Long, reason As String, origin As String
    On Error GoTo failed
    StartEngine
    Set area = Application.Workbooks(sourceName).Worksheets(1).Range("A1:H6")
    req.Add "op", "run"
    req.Add "mode", "inspect"
    req.Add "options", options
    req.Add "a", Capture(area, False, "Measurement")
    Set answerData = Answer(req)
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    Render answerData, report, ""
    Require Not FS.FileExists(destination), Tr("Output file already exists")
    report.SaveAs destination, xlOpenXMLWorkbook
    InspectionSmoke = "OK"
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    reason = Err.Description
cleanup:
    On Error Resume Next
    If Not report Is Nothing Then report.Close False
    StopEngine
    On Error GoTo 0
    If code <> 0 Then InspectionSmoke = origin & " " & CStr(code) & " " & reason
End Function
