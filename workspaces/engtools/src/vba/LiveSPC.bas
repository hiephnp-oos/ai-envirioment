Option Explicit
Private Const FirstPoint As Long = 38
Private Const DataTop As Long = 5
Public Sub NextTab(ByVal anchor As Worksheet, ByVal stem As String, ByRef created As Worksheet)
    Dim tabItem As Object, idx As Long, candidate As String, used As Boolean
    Require Not anchor.Parent.ReadOnly And Not anchor.Parent.ProtectStructure, Tr("Use a writable workbook with unprotected structure.")
    If Len(anchor.Parent.Path) > 0 Then
        Select Case anchor.Parent.FileFormat
        Case xlOpenXMLWorkbook, xlOpenXMLWorkbookMacroEnabled, xlExcel12, xlExcel8, 61
        Case Else
            Err.Raise 5, , Tr("Save the source as an Excel workbook before adding sheets.")
        End Select
    End If
    candidate = stem
    Do
        used = False
        For Each tabItem In anchor.Parent.Sheets
            If StrComp(tabItem.Name, candidate, vbTextCompare) = 0 Then used = True
        Next
        If Not used Then Exit Do
        idx = idx + 1
        candidate = stem & " " & idx
    Loop
    Set created = anchor.Parent.Worksheets.Add(After:=anchor, Count:=1, Type:=xlWorksheet)
    created.Name = candidate
End Sub
Public Sub FinishTab(ByVal ws As Worksheet, ByVal code As Long, ByVal events As Boolean, ByVal screen As Boolean)
    Dim alerts As Boolean
    alerts = Application.DisplayAlerts
    On Error Resume Next
    If code <> 0 And Not ws Is Nothing Then
        Application.DisplayAlerts = False
        ws.Delete
        Application.DisplayAlerts = alerts
    End If
    Application.EnableEvents = events
    Application.ScreenUpdating = screen
    On Error GoTo 0
End Sub
Public Sub MakeSample(ByVal anchor As Worksheet, ByVal kind As String, ByVal seed As Long)
    Dim q As New Dictionary, answerData As Dictionary, ws As Worksheet, values() As Variant
    Dim r As Long, c As Long, h As Long, w As Long, area As Range
    Dim events As Boolean, screen As Boolean, code As Long, reason As String, origin As String
    q.Add "op", "sample"
    q.Add "kind", kind
    q.Add "seed", seed
    Set answerData = Answer(q)
    h = answerData("rows").Count
    w = answerData("rows")(1).Count
    ReDim values(1 To h, 1 To w)
    For r = 1 To h
        For c = 1 To w
            values(r, c) = answerData("rows")(r)(c)
        Next
    Next
    events = Application.EnableEvents
    screen = Application.ScreenUpdating
    On Error GoTo failed
    Application.EnableEvents = False
    Application.ScreenUpdating = False
    Require Not (anchor.Parent Is ThisWorkbook), Tr("Choose a data workbook.")
    StartWork anchor, ws
    Set area = ws.Range("A1").Resize(h, w)
    area.Value2 = values
    area.Columns.ColumnWidth = 17
    area.Rows(1).RowHeight = 24
    area.Rows(1).Interior.Color = RGB(19, 51, 79)
    area.Rows(1).Font.Color = vbWhite
    area.Rows(1).Font.Bold = True
    ws.Cells(1, w + 2).Value2 = Tr("Random seed")
    ws.Cells(2, w + 2).Value2 = seed
    ws.Cells(1, w + 2).ColumnWidth = 19
    ws.Tab.Color = RGB(21, 132, 124)
    area.Select
    RegisterRun ws
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    reason = Err.Description
cleanup:
    FinishTab ws, code, events, screen
    If code <> 0 Then Err.Raise code, origin, reason
End Sub
Public Function LiveDialog(ByRef area As Range) As Boolean
    Dim f As New SPCForm, picked As Range, ix As Long, n As Long, header As Boolean
    Do
        If Not area Is Nothing Then
            If area.Areas.Count = 1 And area.CountLarge > 1 And area.CountLarge <= 1000000 Then
                f.Setup area
                f.Show vbModal
                Select Case f.Request
                Case "advanced"
                    Unload f
                    Exit Function
                Case "draw"
                    ix = f.Reading.ListIndex
                    n = f.GroupSize.ListIndex + 1
                    If ix = 0 Then n = area.Columns.Count
                    If ix > area.Columns.Count Then
                        ix = -1
                        n = area.Columns.Count - 1
                    End If
                    header = f.Headers.Value
                    Unload f
                    BuildLive area, ix, n, header
                    LiveDialog = True
                    Exit Function
                Case "pick"
                Case Else
                    Unload f
                    Err.Raise 18
                End Select
            End If
        End If
        Set picked = Nothing
        On Error Resume Next
        Set picked = Application.InputBox(Tr("Select one rectangle with readings."), Tr("Live SPC"), Type:=8)
        On Error GoTo 0
        If picked Is Nothing Then
            Unload f
            Err.Raise 18
        End If
        Set area = picked
    Loop
End Function
Private Sub AddTrace(ByVal ch As Chart, ByVal label As String, ByVal x As Range, ByVal y As Range, ByVal role As Long)
    Dim lineSeries As Series, ink As Long
    Set lineSeries = ch.SeriesCollection.NewSeries
    lineSeries.Name = label
    lineSeries.XValues = x
    lineSeries.Values = y
    ink = Choose(role, RGB(26, 83, 158), RGB(0, 130, 113), RGB(193, 57, 48), RGB(193, 57, 48), RGB(193, 57, 48))
    With lineSeries
        .Format.Line.ForeColor.RGB = ink
        .Format.Line.Weight = 1.5
        If role = 3 Or role = 4 Then .Format.Line.DashStyle = msoLineDash
        If role = 5 Then .Format.Line.Visible = msoFalse
        .MarkerStyle = xlMarkerStyleNone
        If role = 5 Or (role = 1 And x.Rows.Count <= 100) Then
            .MarkerStyle = IIf(role = 5, xlMarkerStyleCircle, xlMarkerStyleSquare)
            .MarkerSize = IIf(role = 5, 8, 4)
            .MarkerForegroundColor = ink
            .MarkerBackgroundColor = ink
        End If
    End With
End Sub
Private Sub LiveChart(ByVal ws As Worksheet, ByVal n As Long, ByVal groups As Long, ByVal spread As Boolean)
    Dim box As ChartObject, ch As Chart, region As Range, x As Range, y As Range
    Dim startAt As Long, amount As Long, j As Long, label As String, c As Long
    startAt = FirstPoint
    If n = 1 And spread Then startAt = FirstPoint + 1
    amount = groups - startAt + FirstPoint
    Set region = ws.Cells(IIf(spread, 21, 5), 1).Resize(16, 12)
    Set box = ws.ChartObjects.Add(0, region.Top, region.Width, region.Height - 3)
    Set ch = box.Chart
    Do While ch.SeriesCollection.Count > 0
        ch.SeriesCollection(1).Delete
    Loop
    ch.ChartType = xlLine
    ch.PlotVisibleOnly = False
    Set x = ws.Cells(startAt, 1).Resize(amount, 1)
    c = IIf(spread, 6, 2)
    For j = 0 To 4
        Set y = ws.Cells(startAt, IIf(j = 4, IIf(spread, 25, 24), c + j)).Resize(amount, 1)
        If j = 0 Then
            label = CStr(ws.Cells(37, c).Value2)
        Else
            label = Choose(j, Tr("CL"), Tr("LCL"), Tr("UCL"), Tr("Signals"))
        End If
        AddTrace ch, label, x, y, j + 1
    Next
    ch.HasTitle = True
    ch.ChartTitle.Text = ws.Cells(37, c).Value2
    ch.HasLegend = True
    StyleChart ch, "control", amount
End Sub
Private Sub SetFormula(ByVal cellsOut As Range, ByVal expression As String)
    cellsOut.Cells(1, 1).Formula = expression
    If cellsOut.Rows.Count > 1 Then cellsOut.FillDown
End Sub
Private Sub NumberSetting(ByVal target As Range, ByVal low As Long, ByVal high As Long, ByVal whole As Boolean)
    With target.Validation
        .Delete
        .Add Type:=IIf(whole, xlValidateWholeNumber, xlValidateDecimal), AlertStyle:=xlValidAlertStop, Operator:=xlBetween, Formula1:=low, Formula2:=high
        .IgnoreBlank = False
        .ShowError = True
    End With
End Sub
Public Sub BuildLive(ByVal area As Range, ByVal ix As Long, ByVal n As Long, ByVal header As Boolean, Optional ByVal historicalLink As Boolean = False, Optional ByVal baselineCount As Long = 0)
    Dim raw As Variant, typed As Variant, block() As Variant, groups As Long, skip As Long, total As Long
    Dim i As Long, j As Long, r As Long, c As Long, q As New Dictionary, spec As Dictionary
    Dim ws As Worksheet, anchor As Worksheet, labels As Variant, hdr As Variant, settingArea As Range, label As String
    Dim screen As Boolean, events As Boolean, code As Long, reason As String, origin As String, flag As Variant
    Dim phase As String
    Set anchor = area.Parent
    Require Not (anchor.Parent Is ThisWorkbook), Tr("Choose a data workbook.")
    Require area.Areas.Count = 1 And area.CountLarge <= 1000000 And area.CountLarge > 1, Tr("Select one rectangle with readings.")
    Require n >= 1 And n <= 10 And ix >= -1 And ix <= area.Columns.Count, Tr("Check the subgroup size and row count.")
    If ix <= 0 Then Require n = area.Columns.Count + ix, Tr("Check the subgroup size and row count.")
    skip = IIf(header, 1, 0)
    total = area.Rows.Count - skip
    groups = total
    If ix > 0 Then
        Require total Mod n = 0, Tr("The number of readings must be divisible by the subgroup size.")
        groups = total \ n
    End If
    Require groups >= 2 And groups <= 100000, Tr("Check the subgroup size and row count.")
    flag = area.EntireRow.Hidden
    If IsNull(flag) Or flag Then
        If MsgBox(Tr("The selection contains hidden rows. Include all rows?"), vbOKCancel, Tr("Live SPC")) <> vbOK Then Err.Raise 18
    End If
    raw = area.Value2
    typed = area.Value
    ReDim block(1 To groups, 1 To n)
    For i = 1 To groups
        For j = 1 To n
            If ix <= 0 Then
                r = i + skip
                c = j - ix
            Else
                r = (i - 1) * n + j + skip
                c = ix
            End If
            If VarType(raw(r, c)) <> vbDouble Or VarType(typed(r, c)) = vbDate Then Err.Raise 5, "EngTools", Tr("Select numeric readings without blanks.") & " " & area.Cells(r, c).Address
            If historicalLink Then
                block(i, j) = ReadingLink(area.Cells(r, c), True)
            Else
                block(i, j) = raw(r, c)
            End If
        Next
    Next
    q.Add "op", "live"
    q.Add "size", n
    q.Add "count", groups
    Set spec = Answer(q)
    events = Application.EnableEvents
    screen = Application.ScreenUpdating
    On Error GoTo failed
    Application.EnableEvents = False
    Application.ScreenUpdating = False
    label = IIf(n = 1, "I-MR", "Xbar-R")
    phase = "new-sheet"
    StartWork anchor, ws
    phase = "layout"
    ws.Tab.Color = RGB(0, 130, 113)
    ws.Parent.Windows(1).DisplayGridlines = False
    ws.Columns("A:L").ColumnWidth = 10
    ws.Columns("M").ColumnWidth = 2
    ws.Columns("N:W").ColumnWidth = 10
    ws.Range("A1:W37").Font.Name = "Segoe UI"
    ws.Range("A1:L1").Merge
    ws.Range("A1").NumberFormat = "@"
    ws.Range("A1").Value2 = "   " & label & "     /     " & anchor.Name & "!" & area.Address(False, False) & "     /     " & groups & " " & Tr("points") & IIf(groups < IIf(n = 1, 100, 25), "     /     " & Tr("Preliminary"), "")
    ws.Range("N1:W1").Merge
    ws.Range("N1").Value2 = Tr("Working readings")
    ws.Range("N2:W2").Merge
    ws.Range("N2").Value2 = Tr("Only the first n columns are used. One row per group.")
    ws.Range("N3:W3").Merge
    ws.Range("N3").NumberFormat = "@"
    If ix > 0 And header Then ws.Range("N3").Value2 = "  " & CStr(raw(1, ix))
    hdr = Array(Tr("First n readings"), Tr("Sigma multiplier"), Tr("Center"), Tr("Mean range"))
    For j = 0 To 3
        Set settingArea = ws.Cells(2, 1 + j * 3).Resize(1, 3)
        settingArea.Merge
        settingArea.Cells(1, 1).Value2 = hdr(j)
        settingArea.Offset(1).Merge
        settingArea.Offset(1).Interior.Color = RGB(221, 244, 240)
        settingArea.Offset(1).Font.Bold = True
        settingArea.Offset(1).Font.Size = 13
    Next
    ws.Range("A2:L3").HorizontalAlignment = xlCenter
    ws.Range("A2:L3").Font.Color = RGB(0, 91, 85)
    ws.Range("A3").Value2 = n
    If n = 1 Then ws.Range("A3:C3").Interior.Color = RGB(235, 240, 244)
    ws.Range("D3").Value2 = 3
    NumberSetting ws.Range("A3:C3"), IIf(n = 1, 1, 2), n, True
    NumberSetting ws.Range("D3:F3"), 1, 6, False
    ws.Range("G3").Formula = spec("center")
    ws.Range("J3").Formula = spec("range")
    If baselineCount > 0 Then
        Require baselineCount >= 2 And baselineCount < groups And n = 1, "Check baseline"
        ws.Range("G3").Formula = "=AVERAGE(B38:B" & CStr(37 + baselineCount) & ")"
        ws.Range("J3").Formula = "=AVERAGE(F39:F" & CStr(37 + baselineCount) & ")"
        ws.Range("N3").Value2 = "Baseline 1-" & baselineCount
    End If
    ws.Range("G3:L3").NumberFormat = "0.000"
    ws.Range("A4:L4").Merge
    ws.Range("A4").Value2 = Tr("R1 beyond limits   /   R2 nine on one side   /   Edit green cells to recalculate")
    ws.Range("A4").Font.Color = RGB(72, 96, 116)
    ws.Rows(1).RowHeight = 25
    ws.Rows(2).RowHeight = 18
    ws.Rows(3).RowHeight = 24
    ws.Rows(4).RowHeight = 19
    ws.Rows("5:36").RowHeight = 14
    phase = "readings"
    For j = 1 To n
        ws.Cells(4, 13 + j).Value2 = "X" & j
    Next
    With ws.Range("N5").Resize(groups, n)
        If historicalLink Then
            .Formula = block
        Else
            .Value2 = block
        End If
        .Interior.Color = RGB(231, 247, 241)
        .NumberFormat = "0.000"
    End With
    For j = 1 To 9
        ws.Cells(j, 29).Value2 = spec("constants")(j)(1)
        ws.Cells(j, 30).Value2 = spec("constants")(j)(2)
    Next
    ws.Range("AA1").Formula = spec("d2")
    ws.Range("AA2").Formula = spec("d3")
    phase = "formulas"
    labels = Array(Tr("Group"), IIf(n = 1, Tr("Individuals"), Tr("Xbar")), Tr("CL"), Tr("LCL"), Tr("UCL"), IIf(n = 1, Tr("Moving range"), Tr("Range")), Tr("CL"), Tr("LCL"), Tr("UCL"), Tr("Rule X"), Tr("Rule R"))
    For j = 1 To 11
        ws.Cells(37, j).Value2 = labels(j - 1)
        SetFormula ws.Cells(FirstPoint, j).Resize(groups, 1), CStr(spec("formulas")(j))
    Next
    SetFormula ws.Cells(FirstPoint, 24).Resize(groups, 1), CStr(spec("markX"))
    SetFormula ws.Cells(FirstPoint, 25).Resize(groups, 1), CStr(spec("markR"))
    ws.Columns("X:AD").Hidden = True
    ws.Range("B38").Resize(groups, 8).NumberFormat = "0.000"
    ws.Range("J38").Resize(groups, 2).Font.Color = RGB(193, 57, 48)
    With ws.Range("A1:L1,N1:W1,N4:W4,A37:K37")
        .Font.Bold = True
        .Font.Color = vbWhite
        .Interior.Color = RGB(19, 51, 79)
        .VerticalAlignment = xlCenter
    End With
    phase = "calculate"
    ws.Calculate
    Require Not IsError(ws.Range("G3").Value2) And Not IsError(ws.Range("J3").Value2), Tr("Check the subgroup size and row count.")
    phase = "chart-x"
    LiveChart ws, n, groups, False
    phase = "chart-r"
    LiveChart ws, n, groups, True
    phase = "float-charts"
    FloatCharts ws
    phase = "register"
    ws.Range("A1").Select
    RegisterRun ws
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    reason = Err.Description
    If code = 1004 Then reason = reason & " [BuildLive " & phase & "]"
cleanup:
    FinishTab ws, code, events, screen
    If code <> 0 Then Err.Raise code, origin, reason
End Sub
