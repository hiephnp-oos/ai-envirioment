Option Explicit

Public Sub SelectMatching(ByVal area As Range, ByVal id As String, Optional ByVal validation As Boolean)
    Dim matched As Range, cell As Range, criterion As String, ok As Boolean
    Require area.Areas.Count = 1 And area.CountLarge <= 100000, Tr("Select a single rectangular range.")
    If id = "A11" Then
        area.SpecialCells(xlCellTypeVisible).Select
        Exit Sub
    End If
    criterion = "error"
    If Not validation Then criterion = LCase$(InputBox(Tr("Match type"), "EngTools", "error"))
    If Len(criterion) = 0 Then Err.Raise 18
    For Each cell In area.Cells
        Select Case criterion
        Case "error": ok = IsError(cell.Value2)
        Case "blank": ok = IsEmpty(cell.Value2)
        Case "number": ok = VarType(cell.Value2) = vbDouble
        Case "text": ok = VarType(cell.Value2) = vbString
        Case "color": ok = cell.Interior.Color = area.Cells(1, 1).Interior.Color
        Case Else: Err.Raise 5, , Tr("Match type")
        End Select
        If ok Then
            If matched Is Nothing Then
                Set matched = cell
            Else
                Set matched = Application.Union(matched, cell)
            End If
        End If
    Next
    Require Not matched Is Nothing, Tr("No matches")
    matched.Select
End Sub

Private Function RuleText(ByVal cell As Range) As String
    On Error GoTo absent
    If cell.Validation.Type = xlValidateCustom Then
        RuleText = "Unknown custom rule"
        Exit Function
    End If
    RuleText = CStr(cell.Validation.Type) & " " & cell.Validation.Formula1
    If Not cell.Validation.Value Then RuleText = "Invalid " & RuleText
    Exit Function
absent:
    RuleText = "No supported rule"
End Function

Private Function LiteralNumber(ByVal formulaText As String) As String
    Dim i As Long, quoted As Boolean, ch As String, prev As String
    For i = 1 To Len(formulaText)
        ch = Mid$(formulaText, i, 1)
        If ch = """" Then quoted = Not quoted
        If Not quoted And ch Like "#" And InStr("=+-*/^(,<>", prev) > 0 Then
            Dim firstDigit As Long
            firstDigit = i
            Do While i < Len(formulaText)
                If Not Mid$(formulaText, i + 1, 1) Like "[0-9.]" Then Exit Do
                i = i + 1
            Loop
            If Len(LiteralNumber) Then LiteralNumber = LiteralNumber & ", "
            LiteralNumber = LiteralNumber & Mid$(formulaText, firstDigit, i - firstDigit + 1)
        End If
        If ch <> " " Then prev = ch
    Next
End Function

Private Function RowOrigin(ByVal rowArea As Range) As String
    Dim af As AutoFilter, i As Long, cond As String, raw As Variant, num As String
    Dim rejected As Boolean, active As Boolean
    RowOrigin = "Unknown hidden row"
    On Error GoTo uncertain
    If Not rowArea.Parent.FilterMode Then
        RowOrigin = "Manually hidden row"
        Exit Function
    End If
    ' SUBTOTAL may suppress a manually hidden row while filtering is active.
    ' Reconstruct only unambiguous simple numeric criteria without changing filters.
    If rowArea.Parent.ListObjects.Count <> 0 Then Exit Function
    Set af = rowArea.Parent.AutoFilter
    If af Is Nothing Then Exit Function
    If rowArea.Row <= af.Range.Row Or rowArea.Row >= af.Range.Row + af.Range.Rows.Count Then Exit Function
    For i = 1 To af.Filters.Count
        If af.Filters(i).On Then
            If af.Filters(i).Operator <> 0 Then Exit Function
            cond = af.Filters(i).Criteria1
            raw = rowArea.Parent.Cells(rowArea.Row, af.Range.Column + i - 1).Value2
            If VarType(raw) <> vbDouble Then Exit Function
            If Left$(cond, 2) = "<>" Then
                num = Mid$(cond, 3)
            ElseIf Left$(cond, 1) = "=" Then
                num = Mid$(cond, 2)
            Else
                Exit Function
            End If
            If Len(num) = 0 Or num Like "*[!0-9]*" Or Len(num) > 14 Then Exit Function
            active = True
            If (raw = CDbl(num)) = (Left$(cond, 2) = "<>") Then rejected = True
        End If
    Next
    If active Then RowOrigin = IIf(rejected, "Filtered row", "Manually hidden row")
uncertain:
End Function

Public Sub AuditArea(ByVal area As Range, ByVal ws As Worksheet, ByVal lane As Long, ByVal id As String)
    Dim cell As Range, above As Range, below As Range, n As Long, item As String, pattern As String
    Dim kind As String, expected As String, dest As Range
    Dim affected As Long, flags As Variant, finding As Variant, member As Worksheet
    Dim lastRow As Long, rowFlag As String
    Set dest = ws.Cells(1, lane)
    dest.Resize(1, 3).Value2 = Array("Address", "Review", "Evidence")
    dest.Resize(1, 3).Font.Bold = True
    dest.Resize(1, 3).Interior.Color = RGB(210, 234, 232)
    dest.Resize(1, 3).ColumnWidth = 26
    n = 1
    For Each cell In area.Cells
        If id = "C01" Then
            If IsSpillCell(cell) Then GoTo nextAuditCell
            If Not cell.ListObject Is Nothing Then
                If cell.ListObject.ShowTotals Then
                    If cell.Row = cell.ListObject.TotalsRowRange.Row Then GoTo nextAuditCell
                End If
            End If
        End If
        item = ""
        pattern = ""
        expected = ""
        kind = TypeName(cell.Value2)
        If cell.HasFormula Then
            pattern = cell.FormulaR1C1
            kind = "Formula"
        End If
        If cell.Row > area.Row And cell.Row < area.Row + area.Rows.Count - 1 Then
            Set above = cell.Offset(-1)
            Set below = cell.Offset(1)
            If above.HasFormula And below.HasFormula Then
                If above.FormulaR1C1 = below.FormulaR1C1 Then expected = above.FormulaR1C1
            End If
        End If
        If Len(expected) > 0 Then
            If cell.HasFormula Then
                If expected <> pattern And (id = "C01" Or id = "C12") Then item = "Different formula"
            ElseIf IsEmpty(cell.Value2) Then
                If id = "C03" Or id = "C12" Then item = "Gap"
            Else
                If id = "C02" Or id = "C12" Then item = "Constant"
            End If
        End If
        Select Case id
        Case "A16": item = RuleText(cell)
        Case "C04"
            item = kind
            ws.Range(cell.Address).Interior.Color = IIf(cell.HasFormula, RGB(205, 234, 231), RGB(245, 233, 204))
        Case "C07"
            If cell.EntireColumn.Hidden Then item = "Hidden column"
            If cell.EntireRow.Hidden Then
                If lastRow <> cell.Row Then
                    rowFlag = RowOrigin(cell)
                    lastRow = cell.Row
                End If
                item = item & IIf(Len(item), vbLf, "") & rowFlag
            End If
        Case "C09"
            If cell.HasFormula Then item = "Frozen value"
        Case "C11"
            If cell.HasFormula Then item = "Review references"
        End Select
        If id = "C05" Or id = "C12" Then
            If IsError(cell.Value2) Then item = item & IIf(Len(item), vbLf, "") & "Error " & cell.Text
        End If
        If id = "C06" Or id = "C12" Then
            If InStr(pattern, "[") And InStr(pattern, "!") Then item = item & IIf(Len(item), vbLf, "") & "Possible external reference (formula scan only)"
        End If
        If id = "C08" Or id = "C12" Then
            If cell.HasFormula Then
                Dim literals As String
                literals = LiteralNumber(CStr(cell.Formula))
                If Len(literals) Then item = item & IIf(Len(item), vbLf, "") & "Numeric literal " & literals
            End If
        End If
        If Len(item) > 0 Then
            affected = affected + 1
            flags = Array(item)
            If id = "C12" Or id = "C07" Then flags = Split(item, vbLf)
            For Each finding In flags
            n = n + 1
            dest.Cells(n, 1).Value2 = cell.Address
            If id = "C12" Then ws.Hyperlinks.Add Anchor:=dest.Cells(n, 1), Address:="", SubAddress:="'" & Replace(ws.Name, "'", "''") & "'!" & cell.Address, TextToDisplay:=cell.Address
            dest.Cells(n, 2).Value2 = finding
            dest.Cells(n, 3).NumberFormat = "@"
            dest.Cells(n, 3).Value2 = pattern
            Require Not dest.Cells(n, 3).HasFormula, Tr("Invalid settings")
            Next
        End If
nextAuditCell:
    Next
    If id = "C12" Then
        dest.Cells(1, 4).Value2 = "Affected cells"
        dest.Cells(2, 4).Value2 = affected
        dest.Cells(1, 5).Value2 = "Findings"
        dest.Cells(2, 5).Value2 = n - 1
    ElseIf id = "C07" Then
        For Each member In area.Parent.Parent.Worksheets
            If member.Visible <> xlSheetVisible Then
                n = n + 1
                dest.Cells(n, 1).NumberFormat = "@"
                dest.Cells(n, 1).Value2 = member.Name
                dest.Cells(n, 2).Value2 = IIf(member.Visible = xlSheetVeryHidden, "VeryHidden", "Hidden sheet")
            End If
        Next
    End If
    If id <> "C12" Then
        dest.Cells(1, 4).Value2 = "Affected cells"
        dest.Cells(2, 4).Value2 = affected
        dest.Cells(1, 5).Value2 = "Findings"
        dest.Cells(2, 5).Value2 = n - 1
        dest.Cells(1, 4).Resize(1, 2).ColumnWidth = 20
    End If
    If n = 1 Then dest.Cells(2, 1).Value2 = Tr("No matches")
End Sub

Public Function LocalReferences(ByVal area As Range, ByVal mode As String, Optional ByVal oldRef As String, Optional ByVal newRef As String) As Dictionary
    Dim cell As Range, formulas As New Collection, req As New Dictionary
    Require area.CountLarge <= 100000, Tr("Check selected sheet bounds.")
    For Each cell In area.Cells
        If cell.HasFormula Then
            If cell.HasArray And mode = "keep" Then Exit Function
            Require Not cell.HasArray, Tr("Invalid settings")
            formulas.Add Array(cell.Row, cell.Column, cell.Formula)
        End If
    Next
    If formulas.Count = 0 Then Exit Function
    req.Add "op", "references"
    req.Add "formulas", formulas
    If mode = "replace" Then
        req.Add "old", UCase$(oldRef)
        req.Add "new", UCase$(newRef)
    End If
    req.Add "mode", mode
    req.Add "top", area.Row
    req.Add "left", area.Column
    req.Add "bottom", area.Row + area.Rows.Count - 1
    req.Add "right", area.Column + area.Columns.Count - 1
    Set LocalReferences = Answer(req)
End Function

Public Function ReferencePreview(ByVal area As Range) As Collection
    Dim mode As String, response As Dictionary, pending As Collection, firstChange As Collection
    mode = InputBox(Tr("Reference mode"), "EngTools", "absolute")
    If Len(mode) = 0 Then Err.Raise 18
    Require InStr(1, "|absolute|relative|row|column|", "|" & mode & "|", vbBinaryCompare) > 0, Tr("Invalid settings")
    Set response = LocalReferences(area, mode)
    Require Not response Is Nothing, Tr("No matches")
    Set pending = response("formulas")
    Require pending.Count > 0, Tr("No matches")
    Set firstChange = pending.Item(1)
    Require firstChange.Count = 3, Tr("Invalid settings")
    If MsgBox(CStr(pending.Count) & "  /  " & CStr(firstChange.Item(3)), vbOKCancel, Tr("Preview")) <> vbOK Then Err.Raise 18
    Set ReferencePreview = pending
End Function

Public Sub TraceReferences(ByVal ws As Worksheet, ByVal lane As Long, ByVal data As Dictionary)
    Dim edge As Variant, pos As Variant, dest As Range, rowNo As Long
    Require Not data Is Nothing, Tr("No matches")
    Set dest = ws.Cells(1, lane)
    dest.Resize(1, 2).ColumnWidth = 32
    dest.Resize(1, 2).Value2 = Array("Dependent", "Precedent / unresolved")
    dest.Resize(1, 2).Font.Bold = True
    rowNo = 1
    For Each edge In data("edges")
        rowNo = rowNo + 1
        pos = Split(edge(1), ",")
        dest.Cells(rowNo, 1).Value2 = ws.Cells(CLng(pos(0)), CLng(pos(1))).Address
        pos = Split(edge(2), ",")
        dest.Cells(rowNo, 2).Value2 = ws.Cells(CLng(pos(0)), CLng(pos(1))).Address
    Next
    For Each edge In data("unresolved")
        rowNo = rowNo + 1
        dest.Cells(rowNo, 1).Value2 = ws.Cells(edge(1), edge(2)).Address
        dest.Cells(rowNo, 2).Value2 = edge(3)
    Next
    If rowNo = 1 Then dest.Cells(2, 1).Value2 = Tr("No matches")
End Sub

Public Function IsSpillCell(ByVal cell As Object) As Boolean
    On Error GoTo legacy
    IsSpillCell = cell.HasSpill
    Exit Function
legacy:
    If Err.Number <> 438 Then Err.Raise Err.Number, , Err.Description
End Function
