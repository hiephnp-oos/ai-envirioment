Option Explicit
Public Function Selected(ByVal picked As Range) As Range
    Dim tbl As ListObject
    Require picked.Areas.Count = 1, Tr("Select a single rectangular range.")
    Require Not (picked.Parent.Parent Is ThisWorkbook), Tr("Choose a data workbook.")
    Set tbl = picked.Cells(1, 1).ListObject
    If Not tbl Is Nothing Then
        Require Not tbl.DataBodyRange Is Nothing, Tr("The table has no rows.")
        Require tbl.ShowHeaders, Tr("Show table headers.")
        If Not Application.Intersect(picked, tbl.Range) Is Nothing Then
            Require Application.Intersect(picked, tbl.Range).CountLarge = picked.CountLarge, Tr("Selection crosses table boundary.")
            Set picked = tbl.HeaderRowRange.Resize(tbl.DataBodyRange.Rows.Count + 1)
        End If
    End If
    Require picked.CountLarge > 1 And picked.CountLarge <= 3000000, Tr("Include a header and select at most 3 million cells.")
    Set Selected = picked
End Function
Public Function PickSecond() As Range
    Dim r As Range
    On Error Resume Next
    Set r = Application.InputBox(Tr("Select second table with headers."), "EngTools", Type:=8)
    On Error GoTo 0
    If r Is Nothing Then Err.Raise 18
    Set PickSecond = Selected(r)
End Function
Public Function Capture(ByVal area As Range, ByVal visible As Boolean, ByVal numericField As String) As Dictionary
    Dim values As Variant, typed As Variant, r As Long, c As Long, names As New Collection, ids As New Collection
    Dim issue As Dictionary, count As Long, ix As Long
    Set Capture = New Dictionary
    values = area.Value2
    typed = area.Value
    For c = 1 To UBound(values, 2)
        Require VarType(values(1, c)) = vbString, Tr("Headers must be text.")
        names.Add HeaderKey(CStr(values(1, c)))
        If Len(numericField) Then
            If names(c) = HeaderKey(numericField) Then ix = c
        End If
    Next
    For r = 2 To UBound(values)
        If visible Then
            If area.Rows(r).EntireRow.Hidden Then GoTo skipped
        End If
        count = count + 1
        ids.Add area.Row + r - 1
        For c = 1 To UBound(values, 2)
            If VarType(typed(r, c)) = vbDate And c <> ix Then
                Set issue = New Dictionary
                issue.Add "date", values(r, c) + IIf(area.Parent.Parent.Date1904, 1462, 0)
                Set values(r, c) = issue
            ElseIf IsError(values(r, c)) Or (VarType(typed(r, c)) = vbDate And c = ix) Then
                Set issue = New Dictionary
                issue.Add "error", area.Cells(r, c).Text
                Set values(r, c) = issue
            End If
        Next
skipped:
    Next
    If count <> UBound(values) - 1 Then
        Dim compact() As Variant, j As Long
        ReDim compact(1 To count + 1, 1 To UBound(values, 2))
        For r = 1 To count + 1
            j = 1
            If r > 1 Then j = ids(r - 1) - area.Row + 1
            For c = 1 To UBound(values, 2)
                If IsObject(values(j, c)) Then
                    Set compact(r, c) = values(j, c)
                Else
                    compact(r, c) = values(j, c)
                End If
            Next
        Next
        values = compact
    End If
    Capture.Add "rows", values
    Capture.Add "keys", names
    Capture.Add "ids", ids
    Capture.Add "epoch", area.Parent.Parent.Date1904
End Function
Public Function ReadOne(ByVal item As Object, Optional ByVal expectedBytes As Long = -1) As Dictionary
    Dim q As New Dictionary, a As Object, node As Object, code As Long
    Dim handle As Integer, opened As Boolean, raw() As Byte, txt As String, sourcePath As String
    On Error GoTo failed
    sourcePath = item.Path
    Require FS.FileExists(sourcePath), "Input no longer available"
    If expectedBytes < 0 Then expectedBytes = CLng(item.Size)
    Require expectedBytes > 0 And expectedBytes < 16000000, Tr("File too large")
    Call Require((FS.GetFile(sourcePath).Attributes And 1024) = 0, "Unsupported file link")
    handle = FreeFile
    Open sourcePath For Binary Access Read Lock Write As #handle
    opened = True
    Require LOF(handle) = expectedBytes, "Input changed before import"
    ReDim raw(0 To expectedBytes - 1)
    Get #handle, 1, raw
    Require LOF(handle) = expectedBytes, "Input changed during import"
    Close #handle
    opened = False
    q.Add "op", "file"
    If LCase$(FS.GetExtensionName(item.Name)) = "csv" Then
        Set a = Stream(1)
        a.Write raw
        a.Position = 0
        a.Type = 2
        a.Charset = "utf-8"
        txt = a.ReadText
        a.Close
        If Left$(txt, 1) = ChrW(&HFEFF) Then txt = Mid$(txt, 2)
        q.Add "csv", txt
    Else
        Set node = BaseNode()
        node.nodeTypedValue = raw
        q.Add "data", node.Text
    End If
    Erase raw
    Set ReadOne = Answer(q)
    ReadOne.Add "name", item.Name
    Audit "intake", "read", 0, 1
    Exit Function
failed:
    code = Err.Number
    If opened Then Close #handle
    If code = 18 Then Err.Raise 18
    Set ReadOne = New Dictionary
    ReadOne.Add "name", item.Name
    ReadOne.Add "error", True
    Audit "intake", "skip", code, 1
End Function
Public Sub Intake(ByVal folder As Object, ByVal recurse As Boolean, ByVal files As Collection, Optional ByVal csvOnly As Boolean = False)
    Dim count As Long, bytes As Double, cells As Double, visited As Long
    CollectFiles folder, recurse, files, csvOnly, 0, count, bytes, cells, visited
End Sub

Private Sub CollectFiles(ByVal folder As Object, ByVal recurse As Boolean, ByVal files As Collection, ByVal csvOnly As Boolean, ByVal depth As Long, ByRef count As Long, ByRef bytes As Double, ByRef cells As Double, ByRef visited As Long)
    Dim item As Object, ext As String, data As Dictionary, row As Variant, reported As Double
    Call Require((folder.Attributes And 1024) = 0, "Unsupported folder link")
    visited = visited + 1
    Require depth <= 12 And visited <= 1024, "Folder depth or count limit"
    For Each item In folder.Files
        If Left$(item.Name, 2) <> "~$" Then
            ext = LCase$(FS.GetExtensionName(item.Name))
            If csvOnly And ext <> "csv" Then Err.Raise 5, , "CSV only. Unsupported file: " & item.Name
            If ext = "csv" Or ext = "xlsx" Or ext = "xlsm" Then
                Call Require((item.Attributes And 1024) = 0, "Unsupported file link")
                count = count + 1
                reported = CDbl(item.Size)
                bytes = bytes + reported
                Require count <= 256 And bytes <= 32000000, "Batch exceeds 256 files or 32 MB"
                Set data = ReadOne(item, CLng(reported))
                If data.Exists("error") Then
                    Require Not csvOnly, "Invalid CSV: " & item.Name
                Else
                    For Each row In data("rows")
                        cells = cells + row.Count
                        Require cells <= 2000000, "Batch exceeds two million cells"
                    Next
                End If
                files.Add data
            End If
        End If
    Next
    If recurse Then
        For Each item In folder.SubFolders
            If (item.Attributes And 1024) = 0 Then CollectFiles item, True, files, csvOnly, depth + 1, count, bytes, cells, visited
        Next
    End If
End Sub
Public Sub BatchExport(ByVal sheets As Object, ByVal pdf As Boolean, Optional ByVal chosen As Range = Nothing)
    Dim ws As Worksheet, folder As String, path As String, q As Dictionary, result As Dictionary, a As Range
    Dim data As Variant, r As Long, c As Long
    folder = PickFolder()
    PlanExports sheets.Count, folder
    For Each ws In sheets
        path = FreeFileName(folder, FS.GetBaseName(ws.Parent.Name) & "_" & ws.Name, IIf(pdf, ".pdf", ".csv"))
        If Len(ValidationHome()) = 0 Then
            If MsgBox(Tr("Export to ") & path, vbOKCancel) <> vbOK Then Err.Raise 18
        End If
        If pdf Then
            If chosen Is Nothing Then
                SavePdf ws, path
            Else
                SavePdf chosen, path
            End If
        Else
            If chosen Is Nothing Then
                Set a = ws.UsedRange
            Else
                Set a = chosen
            End If
            Require a.CountLarge <= 3000000, Tr("Select a smaller sheet.")
            If a.CountLarge = 1 Then
                ReDim data(1 To 1, 1 To 1)
                data(1, 1) = a.Value2
            Else
                data = a.Value2
            End If
            For r = 1 To UBound(data)
                For c = 1 To UBound(data, 2)
                    If IsError(data(r, c)) Then data(r, c) = a.Cells(r, c).Text
                Next
            Next
            Set q = New Dictionary
            q.Add "op", "csv"
            q.Add "rows", data
            Set result = Answer(q)
            If result("risks") And Len(ValidationHome()) = 0 Then
                If MsgBox(Tr("Formula-like text will receive an apostrophe. Cancel and save as XLSX to preserve exact text. Count: ") & result("risks"), vbOKCancel) <> vbOK Then Err.Raise 18
            End If
            WriteText path, result("csv"), True
            CountCsvExport
        End If
        If Len(ValidationHome()) = 0 Then Application.StatusBar = Replace(ExportNote(0), vbCrLf, " ")
        Audit "export", "saved", 0, 1
    Next
End Sub

Public Function ChartSelection(ByVal area As Range, ByVal onlyVisible As Boolean, ByVal action As String) As Dictionary
    Dim raw As Variant, typedData As Variant, data() As Variant, ids As New Collection, names As New Collection
    Dim r As Long, n As Long, i As Long
    ' A numeric-only single column has no header. Preserve its first reading.
    If area.Columns.Count = 1 And VarType(area.Cells(1, 1).Value) = vbDouble And action <> "gage" And action <> "pareto" Then
        raw = area.Value2
        typedData = area.Value
        For r = 1 To UBound(raw, 1)
            If onlyVisible Then
                If area.Rows(r).EntireRow.Hidden Then GoTo nextRow
            End If
            ids.Add area.Row + r - 1
nextRow:
        Next
        n = ids.Count
        Require n >= 2, Tr("At least two readings are required.")
        ReDim data(1 To n + 1, 1 To 1)
        data(1, 1) = Tr("Measurement")
        names.Add HeaderKey(CStr(data(1, 1)))
        For i = 1 To n
            r = ids(i) - area.Row + 1
            Require VarType(raw(r, 1)) = vbDouble And VarType(typedData(r, 1)) <> vbDate, Tr("Select numeric readings without blanks.")
            data(i + 1, 1) = raw(r, 1)
        Next
        Set ChartSelection = New Dictionary
        ChartSelection.Add "rows", data
        ChartSelection.Add "keys", names
        ChartSelection.Add "ids", ids
        ChartSelection.Add "epoch", area.Parent.Parent.Date1904
    Else
        Set ChartSelection = Capture(area, onlyVisible, "")
    End If
End Function

Public Sub IntakeCsv(ByVal folder As Object, ByVal files As Collection)
    Intake folder, False, files, True
End Sub
