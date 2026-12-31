Option Explicit

Public Function ReadingLink(ByVal sourceCell As Range, Optional ByVal numericOnly As Boolean = False) As String
    Dim ref As String
    ref = "'" & Replace(sourceCell.Parent.Name, "'", "''") & "'!" & sourceCell.Address(False, False)
    If numericOnly Then
        ReadingLink = "=IF(ISNUMBER(" & ref & ")," & ref & ",NA())"
    Else
        ReadingLink = "=IF(ISBLANK(" & ref & "),""""," & ref & ")"
    End If
End Function

Public Function LinkedInputs(ByVal host As Worksheet, ByVal area As Range, ByVal request As Dictionary, ByVal top As Long) As Range
    Dim ids As Collection, n As Long, w As Long, r As Long, c As Long, matrix() As Variant
    Dim src As Range, dest As Range, raw As Variant
    Set ids = request("a")("ids")
    n = ids.Count
    w = area.Columns.Count
    Require n + top <= host.Rows.Count And w <= host.Columns.Count - 32, Tr("Report exceeds worksheet capacity")
    Set dest = host.Cells(top, 1).Resize(n + 1, w)
    Set LinkedInputs = dest
    raw = request("a")("rows")
    With host.Cells(top - 1, 1).Resize(1, 12)
        .Merge
        .Value2 = Tr("Linked inputs - overwrite a cell to override its source")
        .Font.Bold = True
        .Font.Color = vbWhite
        .Interior.Color = RGB(19, 51, 79)
    End With
    dest.Rows(1).NumberFormat = "@"
    For c = 1 To w
        dest.Cells(1, c).Value2 = raw(1, c)
        If VarType(area.Parent.Cells(ids(1), area.Column + c - 1).Value) = vbDate Then dest.Columns(c).NumberFormat = "yyyy-mm-dd hh:mm:ss"
    Next
    dest.Rows(1).Font.Bold = True
    ReDim matrix(1 To n, 1 To w)
    For r = 1 To n
        Set src = area.Parent.Cells(ids(r), area.Column)
        For c = 1 To w
            matrix(r, c) = ReadingLink(src.Cells(1, c))
        Next
    Next
    With dest.Cells(2, 1).Resize(n, w)
        .Interior.Color = RGB(231, 247, 241)
        .Formula = matrix
        .Calculate
    End With
End Function

Public Sub BindGrid(ByVal zone As Range, ByVal inputs As Range, ByVal config As Range, ByVal ix As Long)
    Dim args As String, qualifier As String, attempt As Long, diagnostic As String
    Dim probeResult As Variant
    args = "(" & inputs.Address & "," & config.Address & "," & ix & "," & zone.Rows.Count & "," & zone.Columns.Count & ")"
    SmokeStep "grid-" & ix & "-" & zone.Rows.Count & "x" & zone.Columns.Count
    zone.NumberFormat = "General"
    If InAnalysisSmoke() Then
        SmokeStep "grid-direct"
        probeResult = ETGrid(inputs, config, ix, zone.Rows.Count, zone.Columns.Count)
        Require IsArray(probeResult), "ETGrid direct: " & gridStatus
    End If
    ' Loaded add-ins expose unqualified names. An opened build candidate may need the workbook name.
    For attempt = 1 To 2
        If attempt = 2 Then
            zone.ClearContents
            qualifier = "'" & Replace(ThisWorkbook.Name, "'", "''") & "'!"
        End If
        SmokeStep "grid-formula-" & CStr(attempt)
        gridStatus = "not called"
        zone.FormulaArray = "=" & qualifier & "ETGrid" & args
        zone.Calculate
        If Not IsError(zone.Cells(1, 1).Value2) And gridStatus = "returned" Then
            If InAnalysisSmoke() Then Require zone.Cells(1, 1).Value2 = probeResult(1, 1), "ETGrid header mismatch"
            Require zone.Cells(1, 1).HasArray, "ETGrid array missing"
            If InAnalysisSmoke() And ix = 1 And zone.Columns.Count = 12 Then
                If CStr(probeResult(1, 4)) = Tr("Mean") Then
                    Require Abs(CheckedMetric(zone.Cells(2, 4), "grid-mean") - CDbl(probeResult(2, 4))) < 0.000000001, "Dashboard grid mean"
                End If
            End If
            SmokeStep "grid-ready"
            Exit Sub
        End If
        diagnostic = diagnostic & " [" & attempt & "] " & zone.Cells(1, 1).Text & " " & gridStatus
        If gridStatus <> "not called" Then Exit For
    Next
    Err.Raise vbObjectError + 701, "EngTools", "ETGrid " & zone.Address(False, False) & diagnostic
End Sub

Public Sub BindCard(ByVal ws As Worksheet, ByVal top As Long, ByVal values As Range, Optional ByVal lane As Long = 1)
    Dim i As Long, dest As Range
    For i = 0 To 15
        If i < 4 Then
            Set dest = ws.Cells(top + 2, lane + 3 * i)
        ElseIf i < 15 Then
            Set dest = ws.Cells(top + 7 + 2 * (i - 4), lane + 10)
        Else
            Set dest = ws.Cells(top + 30, lane)
            ws.Cells(top + 4, lane).MergeArea.NumberFormat = "General"
            ws.Cells(top + 4, lane).Formula = "=" & values.Cells(i + 1, 1).Address
        End If
        If dest.NumberFormat = "@" Then dest.MergeArea.NumberFormat = "General"
        dest.Formula = "=" & values.Cells(i + 1, 1).Address
    Next
End Sub
