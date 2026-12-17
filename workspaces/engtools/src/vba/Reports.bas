Option Explicit
Private Const Navy As Long = &H543312
Private Const Teal As Long = &H90810B
Private Function UnescapeCell(ByVal s As String) As String
    UnescapeCell = Replace(Replace(Replace(Replace(s, "%09", vbTab), "%0D", vbCr), "%0A", vbLf), "%25", "%")
End Function
Private Sub PasteBlock(ByVal ws As Worksheet, ByVal ix As Long, ByVal offset As Long, ByVal fieldCount As Long)
    Dim req As New Dictionary, lines As Variant, parts As Variant, y As Long, x As Long, data() As Variant
    Dim zone As Range, raw As String, txt As String, types() As String, typ As String, first As Long
    req.Add "op", "block"
    req.Add "sheet", ix
    req.Add "start", offset
    lines = Split(Query(req), vbLf)
    ReDim data(1 To UBound(lines) + 1, 1 To fieldCount)
    ReDim types(1 To UBound(lines) + 2, 1 To fieldCount)
    Set zone = ws.Cells(offset + 1, 1).Resize(UBound(data), fieldCount)
    For y = 1 To UBound(data)
        parts = Split(lines(y - 1), vbTab)
        For x = 1 To UBound(parts) + 1
            raw = parts(x - 1)
            txt = Mid$(raw, 2)
            types(y, x) = Left$(raw, 1)
            Select Case types(y, x)
            Case "s"
                data(y, x) = UnescapeCell(txt)
            Case "n", "d"
                ' Only canonical finite numeric tokens from the engine reach Val.
                data(y, x) = Val(txt)
            Case "b"
                data(y, x) = (txt = "1")
            End Select
        Next
    Next
    For x = 1 To fieldCount
        first = 1
        For y = 2 To UBound(types)
            typ = types(first, x)
            If types(y, x) <> typ Then
                If typ = "s" Then zone.Cells(first, x).Resize(y - first, 1).NumberFormat = "@"
                If typ = "d" Then zone.Cells(first, x).Resize(y - first, 1).NumberFormat = "yyyy-mm-dd hh:mm:ss"
                first = y
            End If
        Next
    Next
    zone.Value2 = data
    Require VarType(zone.HasFormula) = vbBoolean, Tr("Unexpected formula in report")
    Require Not zone.HasFormula, Tr("Unexpected formula in report")
End Sub
Private Sub DrawChart(ByVal ws As Worksheet, ByVal spec As Dictionary, ByVal fieldCount As Long)
    Dim box As ChartObject, ch As Chart, s As Series, src As Worksheet, extra As Dictionary, k As Variant
    Dim kind As String, n As Long, first As Long, last As Long, axis As Range, j As Long, label As String
    Dim seq As Long, lim As Variant, bounds As Collection, low As Double, high As Double, peak As Double
    Set extra = spec("extra")
    Set src = ws
    If extra.Exists("source") Then Set src = ws.Parent.Worksheets(extra("source"))
    first = spec("start")
    last = spec("end")
    n = last - first + 1
    kind = spec("type")
    Set axis = src.Cells(first, spec("x")).Resize(n, 1)
    Set box = ws.ChartObjects.Add(ws.Cells(1, fieldCount + 2).Left, 12 + ws.ChartObjects.Count * 235, 420, 222)
    Set ch = box.Chart
    Do While ch.SeriesCollection.Count > 0
        ch.SeriesCollection(1).Delete
    Loop
    ch.ChartType = xlLine
    If kind = "bar" Or kind = "fit" Or kind = "pareto" Then ch.ChartType = xlColumnClustered
    If kind = "scatter" Then ch.ChartType = xlXYScatter
    For Each k In spec("y")
        seq = seq + 1
        Set s = ch.SeriesCollection.NewSeries
        s.Name = CStr(src.Cells(1, k).Value2)
        s.XValues = axis
        s.Values = src.Cells(first, k).Resize(n, 1)
        If seq = 1 Then
            s.Format.Fill.ForeColor.RGB = Teal
            s.Format.Line.ForeColor.RGB = Teal
            If kind = "bar" Or kind = "fit" Or kind = "pareto" Then ch.ChartGroups(1).GapWidth = 0
            If kind = "pareto" Then
                For j = 1 To n
                    If Len(src.Cells(first + j - 1, 5).Value2) Then s.Points(j).Format.Fill.ForeColor.RGB = Navy
                Next
            End If
        ElseIf kind = "pareto" Then
            s.ChartType = xlLine
            s.AxisGroup = xlSecondary
            ch.Axes(xlValue, xlSecondary).MinimumScale = 0
            ch.Axes(xlValue, xlSecondary).MaximumScale = 1
            ch.Axes(xlValue, xlSecondary).TickLabels.NumberFormat = "0%"
        ElseIf kind = "fit" Then
            s.ChartType = xlLine
        End If
    Next
    ch.HasTitle = True
    ch.ChartTitle.Text = Left$(CStr(spec("title")), 200)
    ch.HasLegend = (seq > 1)
    If kind = "control" Then
        Set s = ch.SeriesCollection(1)
        For j = 1 To n
            label = CStr(src.Cells(first + j - 1, extra("mark")).Value2)
            If Len(label) > 0 Then
                With s.Points(j)
                    .MarkerStyle = xlMarkerStyleCircle
                    .MarkerBackgroundColor = vbRed
                    .HasDataLabel = True
                    .DataLabel.Text = "R " & label
                End With
            End If
        Next
        For Each k In extra("breaks")
            Vertical ch, (k - 1) / n, Tr("Stage")
        Next
    ElseIf kind = "fit" Then
        Set bounds = extra("edges")
        low = bounds(1)
        high = bounds(2)
        j = 0
        For Each lim In extra("limits")
            j = j + 1
            If Not IsNull(lim) And high > low Then
                Vertical ch, (lim - low) / (high - low), Choose(j, "LSL", "USL", Tr("Target")) & " " & CStr(lim)
            End If
        Next
    End If
End Sub
Private Sub Vertical(ByVal ch As Chart, ByVal ratio As Double, ByVal caption As String)
    Dim x As Double, y As Double, obj As Shape
    If ratio < 0 Then caption = "< " & caption
    If ratio > 1 Then caption = caption & " >"
    ratio = Application.Max(0, Application.Min(1, ratio))
    With ch.PlotArea
        x = .InsideLeft + ratio * .InsideWidth
        y = .InsideTop
        Set obj = ch.Shapes.AddLine(x, y, x, y + .InsideHeight)
    End With
    obj.Line.ForeColor.RGB = vbRed
    Set obj = ch.Shapes.AddTextbox(msoTextOrientationHorizontal, Application.Min(x, 335), y, 80, 16)
    obj.TextFrame.Characters.Text = caption
End Sub
Private Sub DrawFish(ByVal ws As Worksheet, ByVal n As Long)
    Dim i As Long, j As Long, x As Double, y As Double, group As Variant, text As String, sh As Shape
    ws.Shapes.AddLine 450, 230, 1170, 230
    For Each group In Split(Tr("People|Machine|Material|Method|Measurement|Environment"), "|")
        x = 440 + (i Mod 3) * 235
        y = IIf(i < 3, 40, 420)
        ws.Shapes.AddLine x, y, x + 170, 230
        text = group
        For j = 2 To n
            If ws.Cells(j, 1).Value2 = group Then text = text & vbLf & ws.Cells(j, 2).Value2 & " - " & ws.Cells(j, 3).Value2
        Next
        Set sh = ws.Shapes.AddTextbox(msoTextOrientationHorizontal, x, IIf(i < 3, y, y - 105), 192, 110)
        sh.TextFrame.Characters.Text = text
        sh.Fill.ForeColor.RGB = RGB(220, 245, 243)
        i = i + 1
    Next
End Sub
Public Sub Render(ByVal result As Dictionary, ByVal book As Workbook, ByVal folder As String)
    Dim p As Variant, spec As Variant, ws As Worksheet, ix As Long, i As Long, w As Long, n As Long, col As Range
    Dim tmp As Workbook, path As String, msg As String, errNo As Long, origin As String
    On Error GoTo failed
    For Each p In result("sheets")
        SmokeStep "sheet-" & CStr(ix + 1)
        If ix = 0 Then
            Set ws = book.Worksheets(1)
        Else
            Set ws = book.Worksheets.Add(After:=book.Worksheets(book.Worksheets.Count))
        End If
        ws.Name = p("name")
        w = p("width")
        n = p("count")
        Require w <= 16384 And n <= 1048576, Tr("Report exceeds worksheet capacity")
        SmokeStep "paste-" & CStr(ix + 1)
        For i = 0 To n - 1 Step 2000
            PasteBlock ws, ix, i, w
        Next
        SmokeStep "format-" & CStr(ix + 1)
        With ws.Cells(1, 1).Resize(1, w)
            .Font.Bold = True
            .Font.Color = vbWhite
            .Interior.Color = Navy
            .RowHeight = 23
        End With
        For Each col In ws.Cells(1, 1).Resize(Application.Min(1000, n), w).Columns
            col.AutoFit
            col.ColumnWidth = Application.Max(12, Application.Min(45, col.ColumnWidth + 2))
        Next
        If n > 1 Then
            With ws.Cells(2, 1).Resize(n - 1, w)
                .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Signals") & """").Interior.Color = RGB(255, 192, 176)
                .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Stable") & """").Interior.Color = RGB(173, 233, 221)
                .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Unacceptable") & """").Interior.Color = RGB(255, 192, 176)
                .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Acceptable") & """").Interior.Color = RGB(173, 233, 221)
                .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Conditionally acceptable") & """").Interior.Color = RGB(255, 233, 160)
            End With
        End If
        For Each spec In p("charts")
            SmokeStep "chart-" & CStr(ix + 1)
            DrawChart ws, spec, w
        Next
        If p("fish") Then DrawFish ws, n
        If Len(folder) > 0 And Len(p("file")) > 0 Then
            Set tmp = Application.Workbooks.Add(xlWBATWorksheet)
            ws.Copy Before:=tmp.Worksheets(1)
            path = FreeFileName(folder, p("file"), ".xlsx")
            tmp.SaveAs path, xlOpenXMLWorkbook
            tmp.Close False
            Set tmp = Nothing
            Audit "split", "saved", 0, n
        End If
        ix = ix + 1
    Next
    book.Worksheets(1).Activate
    Exit Sub
failed:
    msg = Err.Description
    errNo = Err.Number
    origin = Err.Source
    On Error Resume Next
    If Not tmp Is Nothing Then tmp.Close False
    On Error GoTo 0
    Err.Raise errNo, origin, msg
End Sub
