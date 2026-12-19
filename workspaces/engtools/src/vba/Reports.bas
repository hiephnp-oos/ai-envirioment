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
Private Sub StyleSeries(ByVal s As Series, ByVal kind As String, ByVal seq As Long, ByVal seriesData As Range)
    Dim ink As Long, keyText As String, sampled As Boolean
    ink = RGB(26, 83, 158)
    sampled = seriesData.Rows.Count <= 80
    If (kind = "fit" Or kind = "bar" Or kind = "pareto") And seq = 1 Then
        s.Format.Fill.Solid
        s.Format.Fill.ForeColor.RGB = RGB(24, 140, 141)
        s.Format.Line.ForeColor.RGB = vbWhite
        s.Format.Line.Weight = 0.75
        If kind = "pareto" And seriesData.Rows.Count <= 15 Then
            s.ApplyDataLabels
            s.DataLabels.Font.Size = 9
            s.DataLabels.Position = xlLabelPositionOutsideEnd
        End If
        Exit Sub
    End If
    If kind = "scatter" Then
        If seq = 2 Then
            s.MarkerStyle = xlMarkerStyleNone
            s.Format.Line.Visible = msoTrue
            s.Format.Line.ForeColor.RGB = RGB(0, 130, 113)
            s.Format.Line.Weight = 1.5
            Exit Sub
        End If
        s.Format.Line.Visible = msoFalse
        s.MarkerStyle = xlMarkerStyleCircle
        s.MarkerSize = 5
        s.MarkerBackgroundColor = ink
        s.MarkerForegroundColor = ink
        Exit Sub
    End If
    If seq > 1 And kind <> "fit" And Not (kind = "pareto" And seq = 2) Then
        ink = RGB(193, 57, 48)
        If (kind = "control" And seq = 2) Or s.Name = Tr("Target") Then ink = RGB(0, 130, 113)
    End If
    If kind = "fit" And seq = 3 Then ink = RGB(208, 109, 29)
    With s.Format.Line
        .Visible = msoTrue
        .ForeColor.RGB = ink
        .Weight = 1.65
        If seq > 1 And kind <> "fit" And Not (kind = "pareto" And seq = 2) Then
            .Weight = 1.25
            If ink = RGB(193, 57, 48) Then .DashStyle = msoLineDash
        End If
    End With
    s.MarkerStyle = xlMarkerStyleNone
    If sampled And (seq = 1 Or (kind = "pareto" And seq = 2)) Then
        s.MarkerStyle = xlMarkerStyleSquare
        s.MarkerSize = 5
        s.MarkerForegroundColor = ink
        s.MarkerBackgroundColor = ink
    End If
    If kind = "pareto" And seq = 2 And seriesData.Rows.Count <= 12 Then
        s.ApplyDataLabels
        s.DataLabels.NumberFormat = "0%"
        s.DataLabels.Position = xlLabelPositionAbove
        s.DataLabels.Font.Size = 9
    End If
    If kind = "control" And seq > 1 Then
        keyText = Choose(seq - 1, Tr("CL"), Tr("LCL"), Tr("UCL"))
        If Application.Count(seriesData) > 0 Then
            If Application.Min(seriesData) = Application.Max(seriesData) Then keyText = keyText & "  " & Format$(Application.Max(seriesData), "0.000")
        End If
        s.Name = keyText
    End If
End Sub
Public Sub StyleChart(ByVal ch As Chart, ByVal kind As String, ByVal n As Long)
    With ch.ChartArea
        .Format.Fill.Solid
        .Format.Fill.ForeColor.RGB = vbWhite
        .Format.Line.Visible = msoFalse
        .Font.Name = "Segoe UI"
        .Font.Size = 9
    End With
    ch.PlotArea.Format.Fill.ForeColor.RGB = vbWhite
    ch.PlotArea.Format.Line.Visible = msoFalse
    With ch.ChartTitle.Font
        .Size = 13
        .Bold = True
        .Color = RGB(23, 49, 77)
    End With
    If ch.HasLegend Then ch.Legend.Position = xlLegendPositionBottom
    With ch.Axes(xlValue, xlPrimary)
        .HasMajorGridlines = True
        .MajorGridlines.Format.Line.ForeColor.RGB = RGB(224, 232, 239)
        .MajorGridlines.Format.Line.Weight = 0.65
        .TickLabels.Font.Color = RGB(61, 81, 102)
        .Format.Line.Visible = msoFalse
        .TickLabelPosition = xlTickLabelPositionLow
        If kind = "pareto" Or kind = "bar" Or kind = "fit" Then .MinimumScale = 0
    End With
    With ch.Axes(xlCategory, xlPrimary)
        .TickLabelPosition = xlTickLabelPositionLow
        .TickLabels.Font.Color = RGB(61, 81, 102)
        .Format.Line.ForeColor.RGB = RGB(174, 193, 207)
        If kind = "control" Or kind = "line" Then .TickLabelSpacing = Application.Min(31999, Application.Max(1, (n + 19) \ 20))
        If kind = "fit" Or kind = "bar" Then .TickLabels.NumberFormat = "General"
    End With
End Sub
Private Sub FitTraces(ByVal ch As Chart, ByVal src As Worksheet, ByVal extra As Dictionary)
    Dim item As Variant, seriesItem As Series, ink As Long, n As Long, bars As Boolean
    For Each item In extra("traces")
        n = CLng(item("n"))
        Require n >= 2 And n <= 200, Tr("Invalid settings")
        bars = item("style") = "count"
        Set seriesItem = ch.SeriesCollection.NewSeries
        With seriesItem
            If Not bars Then
                .ChartType = xlXYScatterLinesNoMarkers
                .AxisGroup = xlSecondary
            End If
            .Name = CStr(src.Cells(1, item("y")).Value2)
            .Values = src.Cells(2, item("y")).Resize(n, 1)
            .XValues = src.Cells(2, item("x")).Resize(n, 1)
        End With
        If bars Then
            ch.ChartGroups(1).GapWidth = 0
            With seriesItem.Format
                .Fill.Solid
                .Fill.ForeColor.RGB = RGB(23, 151, 145)
                .Line.ForeColor.RGB = RGB(6, 96, 99)
                .Line.Weight = 0.75
            End With
        Else
            Select Case item("style")
            Case "overall": ink = RGB(28, 54, 140)
            Case "target": ink = RGB(196, 114, 18)
            Case "mean": ink = RGB(16, 62, 70)
            Case Else: ink = RGB(196, 49, 56)
            End Select
            With seriesItem.Format.Line
                .Visible = msoTrue
                .ForeColor.RGB = ink
                .Weight = IIf(item("style") = "overall", 2.2, 1.35)
                If item("style") = "mean" Or item("style") = "target" Then .DashStyle = msoLineDash
            End With
        End If
    Next
    SmokeStep "fit-axes"
    ch.HasAxis(xlCategory, xlSecondary) = True
    ch.HasAxis(xlValue, xlSecondary) = True
    With ch.Axes(xlCategory, xlPrimary)
        .CategoryType = xlCategoryScale
        .AxisBetweenCategories = True
        .TickLabelPosition = xlTickLabelPositionNone
        .MajorTickMark = xlTickMarkNone
    End With
    With ch.Axes(xlCategory, xlSecondary)
        .MaximumScale = extra("x1")
        .MinimumScale = extra("x0")
        .TickLabelPosition = xlTickLabelPositionLow
        .TickLabels.NumberFormat = "General"
        .MajorTickMark = xlTickMarkNone
        .Format.Line.Visible = msoFalse
    End With
    With ch.Axes(xlValue, xlPrimary)
        .MinimumScale = 0
        .MaximumScale = extra("top")
        .MajorUnit = Application.Max(1, Application.RoundUp(extra("top") / 6, 0))
    End With
    With ch.Axes(xlValue, xlSecondary)
        .MinimumScale = 0
        .MaximumScale = extra("top")
        .TickLabelPosition = xlTickLabelPositionNone
        .MajorTickMark = xlTickMarkNone
        .Format.Line.Visible = msoFalse
    End With
End Sub
Private Sub SpecScale(ByVal host As Worksheet, ByVal rowNo As Long, ByVal limits As Dictionary)
    Dim obj As ChartObject, ch As Chart, lineSeries As Series, k As Variant, pad As Double
    SmokeStep "spec-scale"
    Set obj = host.ChartObjects.Add(0, host.Cells(rowNo, 1).Top, host.Cells(rowNo, 1).Resize(1, 8).Width - 8, 82)
    Set ch = obj.Chart
    ch.ChartType = xlXYScatterLinesNoMarkers
    Do While ch.SeriesCollection.Count > 0
        ch.SeriesCollection(1).Delete
    Loop
    For Each k In Array("min", "lsl", "usl", "target")
        If Not IsNull(limits(k)) Then
            Set lineSeries = ch.SeriesCollection.NewSeries
            With lineSeries
                If k = "min" Then
                    .Name = Tr("Observed range")
                    .XValues = Array(limits("min"), limits("max"))
                    .Values = Array(0.5, 0.5)
                    .Format.Line.ForeColor.RGB = RGB(23, 151, 145)
                    .Format.Line.Weight = 7
                Else
                    .Name = UCase$(k) & " " & CStr(limits(k))
                    .XValues = Array(limits(k), limits(k))
                    .Values = Array(0.1, 0.9)
                    .Format.Line.ForeColor.RGB = IIf(k = "target", RGB(196, 114, 18), RGB(196, 49, 56))
                    .Format.Line.Weight = 2
                End If
            End With
        End If
    Next
    ch.HasLegend = True
    ch.Legend.Position = xlLegendPositionTop
    ch.HasTitle = False
    ch.ChartArea.Format.Line.Visible = msoFalse
    ch.ChartArea.Font.Size = 9
    With ch.Axes(xlValue)
        .MinimumScale = 0
        .MaximumScale = 1
        .HasMajorGridlines = False
        .TickLabelPosition = xlTickLabelPositionNone
        .Format.Line.Visible = msoFalse
        .MajorTickMark = xlTickMarkNone
    End With
    pad = (limits("high") - limits("low")) * 0.04
    With ch.Axes(xlCategory)
        .MaximumScale = limits("high") + pad
        .MinimumScale = limits("low") - pad
        .TickLabelPosition = xlTickLabelPositionLow
        .TickLabels.NumberFormat = "General"
    End With
End Sub
Private Sub DrawChart(ByVal ws As Worksheet, ByVal spec As Dictionary, ByVal fieldCount As Long, Optional ByVal gallery As Worksheet = Nothing, Optional ByVal chartTop As Double, Optional ByVal chartWidth As Double, Optional ByVal chartHeight As Double)
    Dim box As ChartObject, ch As Chart, s As Series, src As Worksheet, extra As Dictionary, k As Variant
    Dim kind As String, n As Long, first As Long, last As Long, axis As Range, j As Long, label As String
    Dim seq As Long
    Set extra = spec("extra")
    Set src = ws
    If extra.Exists("source") Then Set src = ws.Parent.Worksheets(extra("source"))
    first = spec("start")
    last = spec("end")
    n = last - first + 1
    kind = spec("type")
    Set axis = src.Cells(first, spec("x")).Resize(n, 1)
    SmokeStep "draw-" & kind
    If gallery Is Nothing Then
        Set box = ws.ChartObjects.Add(ws.Cells(1, fieldCount + 2).Left, 12 + ws.ChartObjects.Count * 248, 460, 234)
    Else
        Set box = gallery.ChartObjects.Add(0, chartTop, chartWidth, chartHeight)
    End If
    Set ch = box.Chart
    Do While ch.SeriesCollection.Count > 0
        ch.SeriesCollection(1).Delete
    Loop
    Select Case kind
    Case "scatter"
        ch.ChartType = xlXYScatterLinesNoMarkers
    Case "fit"
        If extra.Exists("traces") Then
            ch.ChartType = xlColumnClustered
            FitTraces ch, src, extra
            seq = extra("traces").Count
            GoTo seriesReady
        End If
        ch.ChartType = xlColumnClustered
    Case "bar", "pareto"
        ch.ChartType = xlColumnClustered
    Case Else
        ch.ChartType = xlLine
    End Select
    For Each k In spec("y")
        seq = seq + 1
        Set s = ch.SeriesCollection.NewSeries
        s.Name = CStr(src.Cells(1, k).Value2)
        s.XValues = axis
        s.Values = src.Cells(first, k).Resize(n, 1)
        If seq = 1 Then
            If kind = "bar" Or kind = "fit" Or kind = "pareto" Then ch.ChartGroups(1).GapWidth = 0
            StyleSeries s, kind, seq, src.Cells(first, k).Resize(n, 1)
            If kind = "pareto" Then
                For j = 1 To n
                    If Len(src.Cells(first + j - 1, 5).Value2) Then
                        s.Points(j).Format.Fill.ForeColor.RGB = RGB(12, 118, 122)
                    Else
                        s.Points(j).Format.Fill.ForeColor.RGB = RGB(173, 195, 209)
                    End If
                Next
            End If
        ElseIf kind = "pareto" Then
            s.ChartType = xlLine
            s.AxisGroup = xlSecondary
            ch.Axes(xlValue, xlSecondary).MinimumScale = 0
            ch.Axes(xlValue, xlSecondary).MaximumScale = 1.1
            ch.Axes(xlValue, xlSecondary).MajorUnit = 0.2
            ch.Axes(xlValue, xlSecondary).TickLabels.NumberFormat = "0%"
        End If
        If seq > 1 Then StyleSeries s, kind, seq, src.Cells(first, k).Resize(n, 1)
    Next
seriesReady:
    ch.DisplayBlanksAs = xlNotPlotted
    ch.HasTitle = True
    ch.ChartTitle.Text = Left$(CStr(spec("title")), 200)
    ch.HasLegend = (seq > 1)
    SmokeStep "style-" & kind
    StyleChart ch, kind, n
    If kind = "fit" And extra.Exists("traces") Then ch.Axes(xlCategory, xlPrimary).TickLabelPosition = xlTickLabelPositionNone
    If kind = "line" Or kind = "control" Or kind = "scatter" Then
        Dim lo As Double, hi As Double, margin As Double, yRange As Range
        For Each k In spec("y")
            Set yRange = src.Cells(first, k).Resize(n, 1)
            If Application.Count(yRange) > 0 Then
                If margin = 0 Then
                    lo = Application.Min(yRange)
                    hi = Application.Max(yRange)
                    margin = 1
                Else
                    lo = Application.Min(lo, Application.Min(yRange))
                    hi = Application.Max(hi, Application.Max(yRange))
                End If
            End If
        Next
        If hi > lo Then
            margin = (hi - lo) * 0.12
            ch.Axes(xlValue).MaximumScale = hi + margin
            ch.Axes(xlValue).MinimumScale = lo - margin
        End If
    End If
    If kind = "control" Then
        SmokeStep "control-labels"
        Set s = ch.SeriesCollection(1)
        For j = 1 To n
            label = CStr(src.Cells(first + j - 1, extra("mark")).Value2)
            If Len(label) > 0 Then
                With s.Points(j)
                    .MarkerStyle = xlMarkerStyleCircle
                    .MarkerSize = 8
                    .MarkerForegroundColor = RGB(193, 57, 48)
                    .MarkerBackgroundColor = RGB(193, 57, 48)
                    .HasDataLabel = True
                    .DataLabel.Text = IIf(label = Tr("Excluded"), label, Tr("R") & label)
                    .DataLabel.Font.Bold = True
                    .DataLabel.Font.Color = RGB(183, 47, 42)
                End With
            End If
        Next
        For Each k In extra("breaks")
            Vertical ch, (k - 1) / n, Tr("Stage")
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
    obj.Line.ForeColor.RGB = RGB(184, 70, 53)
    obj.Line.DashStyle = msoLineDash
    Set obj = ch.Shapes.AddTextbox(msoTextOrientationHorizontal, Application.Min(x, ch.ChartArea.Width - 88), y, 80, 16)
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
Private Sub ReportCell(ByVal dest As Range, ByVal label As String, ByVal fg As Long, ByVal bg As Long, ByVal fontSize As Long, ByVal strong As Boolean)
    With dest
        .Merge
        .NumberFormat = "@"
        .Cells(1, 1).Value2 = label
        .Interior.Color = bg
        .Font.Color = fg
        .Font.Size = fontSize
        .Font.Bold = strong
        .VerticalAlignment = xlCenter
        .HorizontalAlignment = xlLeft
        .IndentLevel = 1
    End With
End Sub
Private Sub MetricCell(ByVal dest As Range, ByVal info As Dictionary, ByVal key As String, ByVal ink As Long, ByVal tint As Long, ByVal fontSize As Long)
    Dim numbers As Dictionary
    Set numbers = info("numbers")
    ReportCell dest, "-", ink, tint, fontSize, True
    If Not numbers.Exists(key) Then Exit Sub
    If IsNull(numbers(key)) Then Exit Sub
    dest.NumberFormat = "0.000"
    If key = "count" Or key = "miss" Then dest.NumberFormat = "0"
    If key = "low" Or key = "high" Or key = "target" Or key = "max" Or key = "min" Then dest.NumberFormat = "General"
    dest.Cells(1, 1).Value2 = CDbl(numbers(key))
    If fontSize < 15 Then dest.HorizontalAlignment = xlRight
End Sub
Private Sub CapabilityCard(ByVal host As Worksheet, ByVal topRow As Long, ByVal info As Dictionary)
    Dim i As Long, col As Long, tint As Long, ink As Long, colorText As Long
    Dim metrics As Variant, fields As Variant, headings As Variant, r As Long, msg As String
    metrics = Array("cpk", "ppk", "cp", "pp")
    fields = Array("count", "average", "within", "overall", "low", "target", "high", "miss", "min", "median", "max")
    headings = Array("Sample size", "Mean", "Within SD", "Overall SD", "LSL", "Target", "USL", "Out of spec", "Minimum", "Median", "Maximum")
    ink = RGB(19, 51, 79)
    host.Cells(topRow, 1).Resize(33, 1).RowHeight = 15
    host.Cells(topRow, 1).RowHeight = 28
    ReportCell host.Cells(topRow, 1).Resize(1, 12), Tr("Capability") & "    /    " & info("tag"), vbWhite, ink, 13, True
    For i = 0 To 3
        col = 1 + 3 * i
        tint = IIf(i = 0, RGB(221, 244, 240), RGB(241, 246, 250))
        colorText = IIf(i = 0, RGB(0, 100, 92), ink)
        ReportCell host.Cells(topRow + 1, col).Resize(1, 3), Tr(Choose(i + 1, "Cpk", "Ppk", "Cp", "Pp")), colorText, tint, 10, True
        MetricCell host.Cells(topRow + 2, col).Resize(2, 3), info, CStr(metrics(i)), colorText, tint, 19
    Next
    ReportCell host.Cells(topRow + 5, 9).Resize(2, 4), Tr("Study details"), vbWhite, ink, 11, True
    For i = 0 To 10
        r = topRow + 7 + i * 2
        tint = IIf(i Mod 2 = 0, RGB(239, 245, 249), RGB(249, 251, 253))
        ReportCell host.Cells(r, 9).Resize(2, 2), Tr(CStr(headings(i))), ink, tint, 10, False
        MetricCell host.Cells(r, 11).Resize(2, 2), info, CStr(fields(i)), ink, tint, 10
    Next
    msg = CStr(info("verdict"))

    ReportCell host.Cells(topRow + 30, 1).Resize(2, 12), msg, RGB(81, 64, 32), RGB(255, 246, 222), 10, True
End Sub
Private Sub ChartPages(ByVal result As Dictionary, ByVal book As Workbook)
    Dim front As Worksheet, details As Worksheet, gallery As Worksheet, dataSheet As Worksheet, page As Variant, spec As Dictionary
    Dim panel As Dictionary, caption As String, band As Range, rowNo As Long, height As Long
    If result("pages").Count = 0 Then Exit Sub
    Set gallery = book.Worksheets.Add(Before:=book.Worksheets(1))
    gallery.Name = Tr("Charts")
    gallery.Tab.Color = RGB(0, 129, 123)
    gallery.Columns("A:L").ColumnWidth = 11
    gallery.Columns("A:L").Font.Name = "Segoe UI"
    gallery.Activate
    book.Windows(1).DisplayGridlines = False
    Set front = gallery
    rowNo = 1
    For Each page In result("pages")
        If page("diagnostic") And details Is Nothing Then
            Set details = book.Worksheets.Add(After:=front)
            details.Name = Tr("Diagnostics")
            details.Columns("A:L").ColumnWidth = 11
            details.Columns("A:L").Font.Name = "Segoe UI"
            book.Windows(1).DisplayGridlines = False
            Set gallery = details
            rowNo = 1
        End If
        Set dataSheet = book.Worksheets(page("name"))
        Set panel = Nothing
        For Each spec In result("sheets")
            If spec("name") = page("name") Then
                Set panel = spec
                Exit For
            End If
        Next
        Set spec = panel("charts")(page("number"))
        If page("kind") = "fit" Then
            SmokeStep "capability-card"
            CapabilityCard gallery, rowNo, page("panel")
            height = 354
            If spec("extra").Exists("scale") Then height = 270
            DrawChart dataSheet, spec, panel("width"), gallery, gallery.Cells(rowNo + 5, 1).Top, gallery.Cells(rowNo, 1).Resize(1, 8).Width - 8, height
            If height = 270 Then SpecScale gallery, rowNo + 23, spec("extra")("scale")
            rowNo = rowNo + 33
            GoTo nextPage
        End If
        caption = CStr(page("summary"))
        If Len(caption) = 0 Then caption = dataSheet.Name
        Set band = gallery.Cells(rowNo, 1).Resize(1, 12)
        band.Merge
        band.NumberFormat = "@"
        band.Cells(1, 1).Value2 = "  " & Tr("EngTools") & "     /     " & caption
        band.Interior.Color = RGB(19, 51, 79)
        band.Font.Color = vbWhite
        band.Font.Bold = True
        band.Font.Size = 10
        band.RowHeight = 24
        height = 16
        If page("kind") = "pareto" Or page("kind") = "fit" Then height = 23
        gallery.Cells(rowNo + 1, 1).Resize(height, 1).RowHeight = 15
        DrawChart dataSheet, spec, panel("width"), gallery, band.Top + band.Height, band.Width, height * 15
        rowNo = rowNo + height + 2
nextPage:
    Next
    If Not details Is Nothing Then
        front.Activate
        Exit Sub
    End If
    ' Page setup can require a printer driver. Chart generation does not.
    On Error Resume Next
    With gallery.PageSetup
        .Orientation = xlLandscape
        .Zoom = False
        .FitToPagesWide = 1
        .FitToPagesTall = False
        .PrintArea = gallery.Range("A1:L" & (rowNo - 1)).Address
    End With
    On Error GoTo 0
End Sub
Public Sub Render(ByVal result As Dictionary, ByVal book As Workbook, ByVal folder As String, Optional ByVal tablesOnly As Boolean = False)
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
            If Not tablesOnly And spec("extra").Exists("source") Then DrawChart ws, spec, w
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
    If tablesOnly Then
        book.Worksheets(Tr("Capability")).Activate
        Exit Sub
    End If
    SmokeStep "gallery"
    ChartPages result, book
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
