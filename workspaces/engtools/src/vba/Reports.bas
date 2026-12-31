Option Explicit
Private Const Navy As Long = &H543312
Private Const Teal As Long = &H90810B
Private Function UnescapeCell(ByVal s As String) As String
    UnescapeCell = Replace(Replace(Replace(Replace(s, "%09", vbTab), "%0D", vbCr), "%0A", vbLf), "%25", "%")
End Function
Private Sub PasteBlock(ByVal ws As Worksheet, ByVal ix As Long, ByVal offset As Long, ByVal fieldCount As Long, Optional ByVal firstCol As Long = 1)
    Dim req As New Dictionary, lines As Variant, parts As Variant, y As Long, x As Long, data() As Variant
    Dim zone As Range, raw As String, txt As String, types() As String, typ As String, first As Long
    req.Add "op", "block"
    req.Add "sheet", ix
    req.Add "start", offset
    lines = Split(Query(req), vbLf)
    ReDim data(1 To UBound(lines) + 1, 1 To fieldCount)
    ReDim types(1 To UBound(lines) + 2, 1 To fieldCount)
    Set zone = ws.Cells(offset + 1, firstCol).Resize(UBound(data), fieldCount)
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
Private Sub StyleSeries(ByVal s As Series, ByVal kind As String, ByVal seq As Long, ByVal seriesData As Range, Optional ByVal linkedSeries As Boolean = False)
    Dim ink As Long, keyText As String, sampled As Boolean
    ink = RGB(31, 78, 121)
    sampled = seriesData.Rows.Count <= 80
    If (kind = "fit" Or kind = "bar" Or kind = "pareto") And seq = 1 Then
        s.Format.Fill.Solid
        s.Format.Fill.ForeColor.RGB = RGB(91, 139, 190)
        s.Format.Line.ForeColor.RGB = vbWhite
        s.Format.Line.Weight = 0.75
        If kind = "pareto" And seriesData.Rows.Count <= 15 Then
            s.ApplyDataLabels
            s.DataLabels.Font.Size = 9
            s.DataLabels.Position = xlLabelPositionOutsideEnd
        End If
        Exit Sub
    End If
    If kind = "scatter" Or kind = "dots" Then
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
        s.MarkerStyle = xlMarkerStyleCircle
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
        If Not linkedSeries And Application.Count(seriesData) > 0 Then
            If Application.Min(seriesData) = Application.Max(seriesData) Then keyText = keyText & "  " & Format$(Application.Max(seriesData), "0.000")
        End If
        s.Name = keyText
    End If
End Sub
Public Sub StyleChart(ByVal ch As Chart, ByVal kind As String, ByVal n As Long)
    With ch.ChartArea
        .Format.Fill.Solid
        .Format.Fill.ForeColor.RGB = vbWhite
        .Format.Line.Visible = msoTrue
        .Format.Line.ForeColor.RGB = RGB(214, 220, 228)
        .Format.Line.Weight = 0.75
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
        .MajorGridlines.Format.Line.ForeColor.RGB = RGB(234, 238, 242)
        .MajorGridlines.Format.Line.Weight = 0.5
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
        If kind = "bar" Then .TickLabels.NumberFormat = "General"
        If kind = "fit" Then .TickLabels.NumberFormat = "0.000"
    End With
    PolishChart ch, kind
End Sub
' Cosmetic only. A property refused by Excel must never fail a finished report.
Private Sub PolishChart(ByVal ch As Chart, ByVal kind As String)
    Dim i As Long, room As Double
    On Error GoTo skipped
    If ch.HasTitle Then ch.ChartTitle.Left = 6
    If kind <> "control" Then Exit Sub
    If ch.SeriesCollection.Count < 4 Then Exit Sub
    room = ch.ChartArea.Width - ch.PlotArea.Left - 82
    If room < 150 Then Exit Sub
    ch.PlotArea.Width = room
    For i = 2 To 4
        EndLabel ch.SeriesCollection(i), ch.SeriesCollection(i).Name, True
    Next
    ch.HasLegend = False
    Exit Sub
skipped:
    SmokeStep "polish-skipped"
End Sub
Private Sub LineLabel(ByVal s As Series)
    On Error GoTo skipped
    EndLabel s, s.Name, False
    Exit Sub
skipped:
    SmokeStep "polish-skipped"
End Sub
' Native data label on the last point, so it follows linked values.
Private Sub EndLabel(ByVal s As Series, ByVal caption As String, ByVal withValue As Boolean)
    Dim data As Variant, last As Long
    data = s.Values
    last = UBound(data)
    Require Not IsError(data(last)) And Not IsEmpty(data(last)), Tr("Invalid settings")
    With s.Points(last)
        .HasDataLabel = True
        With .DataLabel
            .ShowSeriesName = True
            .ShowCategoryName = False
            .ShowLegendKey = False
            .ShowValue = withValue And InStr(caption, "  ") = 0
            .Separator = " "
            .NumberFormat = IIf(Abs(CDbl(data(last))) < 1, "0.0000", "0.000")
            .Position = xlLabelPositionRight
            .Font.Size = 9
            .Font.Bold = True
            .Font.Color = s.Format.Line.ForeColor.RGB
        End With
    End With
End Sub
Private Sub FitTraces(ByVal ch As Chart, ByVal src As Range, ByVal extra As Dictionary)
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
                .Fill.ForeColor.RGB = RGB(91, 139, 190)
                .Line.ForeColor.RGB = vbWhite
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
            If n = 2 Then LineLabel seriesItem
        End If
    Next
    If extra.Exists("linked") Then
        ' Match automatic frequency scales on both axes, including a peak above the tallest bar.
        Set seriesItem = ch.SeriesCollection.NewSeries
        With seriesItem
            .ChartType = xlLine
            .AxisGroup = xlPrimary
            .Values = src.Cells(2, 13).Resize(extra("traces")(1)("n"), 1)
            .Format.Line.Visible = msoFalse
            .MarkerStyle = xlMarkerStyleNone
            .Name = " "
        End With
        ch.HasAxis(xlCategory, xlSecondary) = True
        ch.HasAxis(xlValue, xlSecondary) = True
        With ch.Axes(xlCategory, xlPrimary)
            .CategoryType = xlCategoryScale
            .AxisBetweenCategories = True
            .TickLabelPosition = xlTickLabelPositionLow
            .TickLabels.NumberFormat = "0.00"
            .TickLabelSpacing = 2
        End With
        With ch.Axes(xlCategory, xlSecondary)
            .MinimumScale = 0
            .MaximumScale = 1
            .TickLabelPosition = xlTickLabelPositionNone
            .MajorTickMark = xlTickMarkNone
            .Format.Line.Visible = msoFalse
        End With
        ch.Axes(xlValue, xlPrimary).MinimumScale = 0
        ch.Axes(xlValue, xlSecondary).MinimumScale = 0
        ch.Axes(xlValue, xlSecondary).TickLabelPosition = xlTickLabelPositionNone
        Exit Sub
    End If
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
Private Sub SpecScale(ByVal host As Worksheet, ByVal rowNo As Long, ByVal limits As Dictionary, Optional ByVal linkedCol As Long = 0, Optional ByVal lane As Long = 1)
    Dim obj As ChartObject, ch As Chart, lineSeries As Series, k As Variant, pad As Double
    Dim linkRow As Long
    linkRow = 18
    SmokeStep "spec-scale"
    Set obj = host.ChartObjects.Add(host.Cells(rowNo, lane).Left, host.Cells(rowNo, lane).Top, host.Cells(rowNo, lane).Resize(1, 8).Width - 8, 82)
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
                If linkedCol > 0 Then
                    .XValues = host.Cells(linkRow, linkedCol).Resize(2, 1)
                    If k <> "min" Then .Name = UCase$(k)
                End If
            End With
        End If
        linkRow = linkRow + 2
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
    If linkedCol > 0 Then
        ch.PlotVisibleOnly = False
        Exit Sub
    End If
    pad = (limits("high") - limits("low")) * 0.04
    With ch.Axes(xlCategory)
        .MaximumScale = limits("high") + pad
        .MinimumScale = limits("low") - pad
        .TickLabelPosition = xlTickLabelPositionLow
        .TickLabels.NumberFormat = "General"
    End With
End Sub
Private Sub DrawChart(ByVal ws As Worksheet, ByVal spec As Dictionary, ByVal fieldCount As Long, Optional ByVal gallery As Worksheet = Nothing, Optional ByVal chartTop As Double, Optional ByVal chartWidth As Double, Optional ByVal chartHeight As Double, Optional ByVal firstCol As Long = 1, Optional ByVal lane As Long = 1)
    Dim box As ChartObject, ch As Chart, s As Series, src As Range, extra As Dictionary, k As Variant
    Dim kind As String, n As Long, first As Long, last As Long, axis As Range, j As Long, label As String
    Dim seq As Long
    Set extra = spec("extra")
    Set src = ws.Cells(1, firstCol)
    If extra.Exists("source") Then Set src = ws.Parent.Worksheets(extra("source")).Cells(1, 1)
    first = spec("start")
    last = spec("end")
    n = last - first + 1
    kind = spec("type")
    Set axis = src.Cells(first, spec("x")).Resize(n, 1)
    SmokeStep "draw-" & kind
    If gallery Is Nothing Then
        Set box = ws.ChartObjects.Add(ws.Cells(1, fieldCount + 2).Left, 12 + ws.ChartObjects.Count * 248, 460, 234)
    Else
        Set box = gallery.ChartObjects.Add(gallery.Cells(1, lane).Left, chartTop, chartWidth, chartHeight)
    End If
    Set ch = box.Chart
    Do While ch.SeriesCollection.Count > 0
        ch.SeriesCollection(1).Delete
    Loop
    Select Case kind
    Case "dots"
        ch.ChartType = xlXYScatter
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
            StyleSeries s, kind, seq, src.Cells(first, k).Resize(n, 1), extra.Exists("linked")
            If kind = "pareto" And Not extra.Exists("linked") Then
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
            ch.Axes(xlValue, xlSecondary).MaximumScale = 1
            ch.Axes(xlValue, xlSecondary).MajorUnit = 0.2
            ch.Axes(xlValue, xlSecondary).TickLabels.NumberFormat = "0%"
        End If
        If seq > 1 Then StyleSeries s, kind, seq, src.Cells(first, k).Resize(n, 1), extra.Exists("linked")
        If kind = "control" And extra.Exists("linked") And seq > 1 Then s.Name = Choose(seq - 1, Tr("CL"), Tr("LCL"), Tr("UCL"))
    Next
seriesReady:
    If firstCol > 1 Then ch.PlotVisibleOnly = False
    ch.DisplayBlanksAs = xlNotPlotted
    ch.HasTitle = True
    ch.ChartTitle.Text = Left$(CStr(spec("title")), 200)
    ch.HasLegend = (seq > 1)
    SmokeStep "style-" & kind
    StyleChart ch, kind, n
    If kind = "fit" And extra.Exists("traces") Then
        If extra.Exists("linked") Then
            ch.Axes(xlCategory, xlPrimary).TickLabels.NumberFormat = "0.000"
        Else
            ch.Axes(xlCategory, xlPrimary).TickLabelPosition = xlTickLabelPositionNone
        End If
    End If
    ' First MR is intentionally #N/A. Linked charts use automatic scaling.
    If Not extra.Exists("linked") And (kind = "line" Or kind = "control" Or kind = "scatter") Then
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
        If extra.Exists("signalCol") Then
            Set s = ch.SeriesCollection.NewSeries
            s.Name = Tr("Signals")
            s.XValues = axis
            SmokeStep "bind-signal"
            s.Values = src.Cells(first, extra("signalCol")).Resize(n, 1)
            s.Format.Line.Visible = msoFalse
            s.MarkerStyle = xlMarkerStyleCircle
            s.MarkerSize = 8
            s.MarkerForegroundColor = RGB(193, 57, 48)
            s.MarkerBackgroundColor = RGB(193, 57, 48)
            SmokeStep "signal-ready"
            Exit Sub
        End If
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
Public Sub DrawFish(ByVal ws As Worksheet, ByVal n As Long, Optional ByVal lane As Long = 1)
    Dim i As Long, j As Long, x As Double, y As Double, group As Variant, text As String, sh As Shape
    Dim originX As Double, owner As String, height As Double, spine As Double
    Dim boxes As New Collection, groupText As String
    ws.Columns(lane).Resize(, 4).AutoFit
    For j = lane To lane + 3
        If ws.Columns(j).ColumnWidth > 40 Then ws.Columns(j).ColumnWidth = 40
    Next
    originX = ws.Cells(1, lane + 6).Left
    owner = "EngTools.H04." & WorkTag(ws, "Run") & "." & lane
    For j = ws.Shapes.Count To 1 Step -1
        If ws.Shapes(j).AlternativeText = owner Or ws.Shapes(j).AlternativeText = "Effect." & owner Then ws.Shapes(j).Delete
    Next
    ' A different prefix keeps the effect box out of the six cause boxes.
    height = 110
    For Each group In Split(Tr("People|Machine|Material|Method|Measurement|Environment"), "|")
        x = originX + (i Mod 3) * 235
        groupText = group
        For j = 2 To n
            If ws.Cells(j, lane).Value2 = group Then groupText = groupText & vbLf & ws.Cells(j, lane + 1).Value2 & " - " & ws.Cells(j, lane + 2).Value2
        Next
        Set sh = ws.Shapes.AddTextbox(msoTextOrientationHorizontal, x, 20, 220, 110)
        sh.AlternativeText = owner
        sh.TextFrame2.WordWrap = msoTrue
        sh.TextFrame2.TextRange.Text = groupText
        sh.TextFrame2.TextRange.Font.Size = 11
        sh.Height = Application.Max(110, sh.TextFrame2.TextRange.BoundHeight + 18)
        height = Application.Max(height, sh.Height)
        sh.Fill.ForeColor.RGB = RGB(220, 245, 243)
        boxes.Add sh
        i = i + 1
    Next
    spine = height + 83
    ws.Shapes.AddLine(originX, spine, originX + 720, spine).AlternativeText = owner
    For i = 1 To boxes.Count
        Set sh = boxes(i)
        sh.Top = IIf(i <= 3, 20 + height - sh.Height, spine + 63)
        y = IIf(i <= 3, sh.Top + sh.Height, sh.Top)
        ws.Shapes.AddLine(sh.Left + 40, y, sh.Left + 170, spine).AlternativeText = owner
    Next
    Set sh = ws.Shapes.AddTextbox(msoTextOrientationHorizontal, originX + 720, spine - 30, 110, 60)
    sh.AlternativeText = "Effect." & owner
    sh.TextFrame2.WordWrap = msoTrue
    sh.TextFrame2.TextRange.Text = "Problem / Effect"
    sh.TextFrame2.TextRange.Font.Size = 12
    sh.TextFrame2.TextRange.Font.Bold = msoTrue
    sh.Fill.ForeColor.RGB = RGB(255, 246, 222)
End Sub

Public Sub PageFish(ByVal ws As Worksheet, ByVal lane As Long)
    Dim item As Shape, lastRow As Long, lastColumn As Long
    For Each item In ws.Shapes
        If InStr(item.AlternativeText, "EngTools.H04.") > 0 Then
            lastRow = Application.Max(lastRow, item.BottomRightCell.Row)
            lastColumn = Application.Max(lastColumn, item.BottomRightCell.Column)
        End If
    Next
    If lastRow = 0 Then Exit Sub
    ' Page setup needs a printer driver; the diagram stays valid without one.
    On Error Resume Next
    With ws.PageSetup
        .PrintArea = ws.Range(ws.Cells(1, lane), ws.Cells(lastRow + 1, lastColumn + 1)).Address
        .Orientation = xlLandscape
        .Zoom = False
        .FitToPagesWide = 1
        .FitToPagesTall = 1
    End With
    On Error GoTo 0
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
Private Sub CapabilityCard(ByVal host As Worksheet, ByVal topRow As Long, ByVal info As Dictionary, Optional ByVal lane As Long = 1)
    Dim i As Long, col As Long, tint As Long, ink As Long, colorText As Long
    Dim metrics As Variant, fields As Variant, headings As Variant, r As Long, msg As String
    metrics = Array("cpk", "ppk", "cp", "pp")
    fields = Array("count", "average", "within", "overall", "low", "target", "high", "miss", "min", "median", "max")
    headings = Array("Sample size", "Mean", "Within SD", "Overall SD", "LSL", "Target", "USL", "Out of spec", "Minimum", "Median", "Maximum")
    ink = RGB(19, 51, 79)
    host.Cells(topRow, lane).Resize(33, 1).RowHeight = 15
    host.Cells(topRow, 1).RowHeight = 28
    ReportCell host.Cells(topRow, lane).Resize(1, 12), Tr("Capability") & "    /    " & info("tag"), vbWhite, ink, 14, True
    For i = 0 To 3
        col = 1 + 3 * i
        tint = RGB(241, 246, 250)
        colorText = ink
        ReportCell host.Cells(topRow + 1, lane + col - 1).Resize(1, 3), Tr(Choose(i + 1, "Cpk", "Ppk", "Cp", "Pp")), colorText, tint, 10, True
        MetricCell host.Cells(topRow + 2, lane + col - 1).Resize(2, 3), info, CStr(metrics(i)), colorText, tint, 19
    Next
    ReportCell host.Cells(topRow + 5, lane + 8).Resize(2, 4), Tr("Study details"), vbWhite, ink, 11, True
    For i = 0 To 10
        r = topRow + 7 + i * 2
        tint = IIf(i Mod 2 = 0, RGB(239, 245, 249), RGB(249, 251, 253))
        ReportCell host.Cells(r, lane + 8).Resize(2, 2), Tr(CStr(headings(i))), ink, tint, 10, False
        MetricCell host.Cells(r, lane + 10).Resize(2, 2), info, CStr(fields(i)), ink, tint, 10
    Next
    msg = CStr(info("verdict"))
    ReportCell host.Cells(topRow + 4, lane).Resize(1, 12), msg, RGB(81, 64, 32), RGB(255, 246, 222), 10, True
    host.Cells(topRow + 4, lane).MergeArea.WrapText = True
    host.Rows(topRow + 4).RowHeight = 30

    ReportCell host.Cells(topRow + 30, lane).Resize(2, 12), msg, RGB(81, 64, 32), RGB(255, 246, 222), 10, True
End Sub
Private Sub ColorStatus(ByVal ws As Worksheet, ByVal n As Long, ByVal w As Long, Optional ByVal lane As Long = 1)
    If n > 1 Then
        With ws.Cells(2, lane).Resize(n - 1, w)
            .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Signals") & """").Interior.Color = RGB(255, 192, 176)
            .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Stable") & """").Interior.Color = RGB(173, 233, 221)
            .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Unacceptable") & """").Interior.Color = RGB(255, 192, 176)
            .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Acceptable") & """").Interior.Color = RGB(173, 233, 221)
            .FormatConditions.Add(xlCellValue, xlEqual, "=""" & Tr("Conditionally acceptable") & """").Interior.Color = RGB(255, 233, 160)
        End With
    End If
End Sub

Public Sub RenderQuick(ByVal result As Dictionary, ByVal target As Worksheet, ByVal action As String, ByVal area As Range, ByVal request As Dictionary, Optional ByVal lane As Long = 1)
    Dim offsets As New Dictionary, page As Variant, panel As Variant, ix As Long, pos As Long
    Dim firstCol As Long, w As Long, n As Long, nextRow As Long, summaryName As String
    Require result("pages").Count > 0, Tr("Invalid settings")
    If action = "dashboard" Then summaryName = Tr("Dashboard")
    If action = "gage" Then summaryName = Tr("Variation")
    For Each page In result("pages")
        If Not offsets.Exists(page("name")) Then offsets.Add page("name"), 0
    Next
    nextRow = 1
    Dim inputs As Range, meta As New Dictionary, config As Range, firstHidden As Long, inputRow As Long
    inputRow = 3
    For Each page In result("pages")
        Select Case page("kind")
        Case "fit": inputRow = inputRow + 33
        Case "pareto": inputRow = inputRow + 25
        Case Else: inputRow = inputRow + 18
        End Select
    Next
    For Each panel In result("sheets")
        If panel("name") = summaryName Then inputRow = inputRow + panel("count") + 1
    Next
    If area.Parent Is target Then
        If area.Rows.Count = request("a")("ids").Count + 1 Then
            Set inputs = area
        Else
            Set inputs = LinkedInputs(target, area, request, Application.Max(inputRow, area.Row + area.Rows.Count + 2))
        End If
    Else
        Set inputs = LinkedInputs(target, area, request, inputRow)
    End If
    meta.Add "mode", action
    meta.Add "options", request("options")
    firstHidden = Application.Max(lane + 13, inputs.Column + inputs.Columns.Count + 1)
    firstCol = firstHidden
    For Each panel In result("sheets")
        If panel("name") = summaryName Or offsets.Exists(panel("name")) Then
            w = panel("width")
            n = panel("count")
            Require n <= target.Rows.Count - 2 And firstCol + w - 1 <= target.Columns.Count, Tr("Report exceeds worksheet capacity")
            If panel("name") = summaryName Then
                pos = lane
                nextRow = n + 2
                SmokeStep "format-status"
                ColorStatus target, n, w, lane
                SmokeStep "status-ready"
                With target.Cells(1, lane).Resize(1, w)
                    .Interior.Color = Navy
                    .Font.Color = vbWhite
                    .Font.Bold = True
                End With
            Else
                pos = firstCol
                firstCol = firstCol + w
            End If
            offsets(panel("name")) = pos
            Require firstCol <= target.Columns.Count, Tr("Report exceeds worksheet capacity")
            Set config = target.Cells(1, firstCol).Resize(2, 1)
            config.NumberFormat = "@"
            config.Cells(1, 1).Value2 = JsonConverter.ConvertToJson(meta)
            config.Cells(2, 1).Value2 = panel("name")
            firstCol = firstCol + 1
            BindGrid target.Cells(1, pos).Resize(n, w), inputs, config, ix
        End If
        ix = ix + 1
    Next
    ChartPages result, target.Parent, target, offsets, nextRow, lane
    target.Cells(1, firstHidden).Resize(1, firstCol - firstHidden).EntireColumn.Hidden = True
    target.Calculate
End Sub

Private Sub ChartPages(ByVal result As Dictionary, ByVal book As Workbook, Optional ByVal target As Worksheet = Nothing, Optional ByVal offsets As Dictionary = Nothing, Optional ByVal startRow As Long = 1, Optional ByVal lane As Long = 1, Optional ByVal standaloneXlsx As Boolean = False)
    Dim front As Worksheet, details As Worksheet, gallery As Worksheet, dataSheet As Worksheet, page As Variant, spec As Dictionary
    Dim panel As Dictionary, caption As String, band As Range, rowNo As Long, height As Long
    If result("pages").Count = 0 Then Exit Sub
    Dim firstCol As Long
    firstCol = 1
    If target Is Nothing Then
        Set gallery = book.Worksheets.Add(Before:=book.Worksheets(1))
        gallery.Name = Tr("Charts")
    Else
        Set gallery = target
    End If
    gallery.Tab.Color = RGB(0, 129, 123)
    gallery.Cells(1, lane).Resize(1, 12).EntireColumn.ColumnWidth = 11
    gallery.Cells(1, lane).Resize(startRow + result("pages").Count * 33, 12).Font.Name = "Segoe UI"
    gallery.Activate
    book.Windows(1).DisplayGridlines = False
    Set front = gallery
    rowNo = startRow
    If startRow > 1 Then
        gallery.Cells(1, lane).Resize(1, 12).EntireColumn.ColumnWidth = 15
        gallery.Cells(1, lane).Resize(startRow - 1, 12).WrapText = True
        gallery.Cells(1, lane).Resize(startRow - 1, 12).Rows.AutoFit
    End If
    For Each page In result("pages")
        If target Is Nothing And page("diagnostic") And details Is Nothing Then
            Set details = book.Worksheets.Add(After:=front)
            details.Name = Tr("Diagnostics")
            details.Columns("A:L").ColumnWidth = 11
            details.Columns("A:L").Font.Name = "Segoe UI"
            book.Windows(1).DisplayGridlines = False
            Set gallery = details
            rowNo = 1
        End If
        If target Is Nothing Then
            Set dataSheet = book.Worksheets(page("name"))
        Else
            Set dataSheet = target
            firstCol = offsets(page("name"))
            Require firstCol > 0 And rowNo <= target.Rows.Count - 33, Tr("Report exceeds worksheet capacity")
        End If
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
            CapabilityCard gallery, rowNo, page("panel"), lane
            If Not target Is Nothing Then BindCard gallery, rowNo, gallery.Cells(2, firstCol + 13), lane
            height = 354
            If spec("extra").Exists("scale") Then height = 270
            DrawChart dataSheet, spec, panel("width"), gallery, gallery.Cells(rowNo + 5, lane).Top, gallery.Cells(rowNo, lane).Resize(1, 8).Width - 8, height, firstCol, lane
            If height = 270 Then SpecScale gallery, rowNo + 23, spec("extra")("scale"), IIf(target Is Nothing, 0, firstCol + 13), lane
            rowNo = rowNo + 33
            GoTo nextPage
        End If
        caption = CStr(page("summary"))
        If Len(caption) = 0 Then caption = dataSheet.Name
        Set band = gallery.Cells(rowNo, lane).Resize(1, 12)
        band.Merge
        band.NumberFormat = "@"
        band.Cells(1, 1).Value2 = "  " & Tr("EngTools") & "     /     " & caption
        If Not target Is Nothing Then
            band.NumberFormat = "General"
            band.Cells(1, 1).Formula = "=" & gallery.Cells(page("number") + 1, firstCol + spec("extra")("captionCol") - 1).Address
        End If
        band.Interior.Color = RGB(19, 51, 79)
        band.Font.Color = vbWhite
        band.Font.Bold = True
        band.Font.Size = 10
        band.RowHeight = 24
        height = 16
        If page("kind") = "pareto" Or page("kind") = "fit" Then height = 23
        gallery.Cells(rowNo + 1, lane).Resize(height, 1).RowHeight = 15
        DrawChart dataSheet, spec, panel("width"), gallery, band.Top + band.Height, band.Width, height * 15, firstCol, lane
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
        If result("pages").Count = 1 And result("pages")(1)("kind") = "fit" Then .FitToPagesTall = 1
        ' Excel stores PrintArea as a sheet-scoped defined name. Standalone XLSX forbids names.
        If Not standaloneXlsx Then .PrintArea = gallery.Range("A1:L" & (rowNo - 1)).Offset(0, lane - 1).Address
    End With
    On Error GoTo 0
End Sub
Public Sub Render(ByVal result As Dictionary, ByVal book As Workbook, ByVal folder As String, Optional ByVal tablesOnly As Boolean = False, Optional ByVal standaloneXlsx As Boolean = False)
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
        ColorStatus ws, n, w
        For Each spec In p("charts")
            SmokeStep "chart-" & CStr(ix + 1)
            If Not tablesOnly And spec("extra").Exists("source") Then DrawChart ws, spec, w
        Next
        If p("fish") Then DrawFish ws, n
        If Len(folder) > 0 And Len(p("file")) > 0 Then
            Set tmp = Application.Workbooks.Add(xlWBATWorksheet)
            ws.Copy Before:=tmp.Worksheets(1)
            path = FreeFileName(folder, p("file"), ".xlsx")
            SaveGenerated tmp, path, n
            Audit "split", "saved", 0, n
        End If
        ix = ix + 1
    Next
    If tablesOnly Then
        book.Worksheets(Tr("Capability")).Activate
        Exit Sub
    End If
    SmokeStep "gallery"
    ChartPages result, book, standaloneXlsx:=standaloneXlsx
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

Public Sub RenderSnapshot(ByVal result As Dictionary, ByVal ws As Worksheet, ByVal lane As Long, ByVal tablesOnly As Boolean, ByVal folder As String, ByRef fishLane As Long, ByRef fishRows As Long)
    Dim panel As Variant, spec As Variant, ix As Long, i As Long, w As Long, n As Long, chartRow As Long
    Dim region As Range, tmp As Workbook, reason As String, code As Long
    On Error GoTo failed
    chartRow = 2
    For Each panel In result("sheets")
        w = panel("width")
        n = panel("count")
        Require lane + w - 1 <= ws.Columns.Count And n <= ws.Rows.Count, Tr("Report exceeds worksheet capacity")
        For i = 0 To n - 1 Step 2000
            PasteBlock ws, ix, i, w, lane
        Next
        Set region = ws.Cells(1, lane).Resize(n, w)
        Select Case panel("name")
        Case Tr("Frozen"): ws.CustomProperties.Add "EngTools1Frozen", region.Address
        Case Tr("History"): ws.CustomProperties.Add "EngTools1History", region.Address
        Case Tr("Baseline"): ws.CustomProperties.Add "EngTools1Baseline", region.Address
        End Select
        region.Rows(1).Interior.Color = Navy
        region.Rows(1).Font.Color = vbWhite
        region.Rows(1).Font.Bold = True
        region.ColumnWidth = 16
        region.Font.Size = 10
        region.Rows(1).WrapText = True
        region.Rows(1).Rows.AutoFit
        region.Cells(1, 1).AddComment CStr(panel("name")) & " / " & Tr("Snapshot")
        ColorStatus ws, n, w, lane
        If Not tablesOnly Then
            For Each spec In panel("charts")
                If Not spec("extra").Exists("source") Then
                    Require lane + w + 13 <= ws.Columns.Count, Tr("Report exceeds worksheet capacity")
                    DrawChart ws, spec, w, ws, ws.Cells(chartRow, lane).Top, 520, 232, lane, lane + w + 1
                    chartRow = chartRow + 20
                End If
            Next
        End If
        If Len(folder) > 0 And Len(panel("file")) > 0 Then
            Set tmp = Application.Workbooks.Add(xlWBATWorksheet)
            region.Copy Destination:=tmp.Worksheets(1).Range("A1")
            Dim targetPath As String
            targetPath = FreeFileName(folder, panel("file"), ".xlsx")
            SaveGenerated tmp, targetPath, n
            Audit "export", "saved", 0, n
        End If
        If panel("fish") Then
            fishLane = lane
            fishRows = n
            lane = lane + 18
        End If
        lane = lane + w + 2
        If chartRow > 2 Then lane = lane + 12
        ix = ix + 1
    Next
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    If Not tmp Is Nothing Then tmp.Close False
    Err.Raise code, "RenderSnapshot", reason
End Sub

Public Function StyleOutput(ByVal ws As Worksheet, ByVal inputs As Range, ByVal lane As Long, ByVal kind As String, ByVal live As Boolean, ByVal id As String) As Range
    Dim first As Range, strip As Range
    If id = "B13" Or id = "A10" Or id = "C10" Then
        If Not inputs Is Nothing Then Set StyleOutput = inputs.Cells(1, 1)
        Exit Function
    End If
    Set first = ws.Cells(1, lane)
    If IsEmpty(first.Value2) Then Exit Function
    Set StyleOutput = first
    If kind = "audit" Or kind = "data" Then
        Dim headingWidth As Long
        headingWidth = 1
        Do While lane + headingWidth <= ws.Columns.Count
            If IsEmpty(ws.Cells(1, lane + headingWidth).Value2) Then Exit Do
            headingWidth = headingWidth + 1
        Loop
        With first.Resize(1, headingWidth)
            .Font.Size = 11
            .Font.Bold = True
            .Font.Color = vbWhite
            .Interior.Color = RGB(19, 51, 79)
            .WrapText = True
            .Rows.AutoFit
        End With
    End If
    If inputs Is Nothing Or lane < 3 Then Exit Function
    ' Use one previously empty gutter column only on this new working sheet.
    If lane - 2 < inputs.Column + inputs.Columns.Count Then Exit Function
    Set strip = ws.Cells(1, lane - 2).Resize(5, 1)
    If Application.CountA(strip) <> 0 Then Exit Function
    strip.ColumnWidth = 26
    strip.Font.Name = "Segoe UI"
    strip.Font.Size = 10
    strip.Font.Color = RGB(23, 56, 73)
    strip.Interior.Color = RGB(241, 246, 250)
    strip.WrapText = True
    strip.NumberFormat = "@"
    strip.Cells(1, 1).Value2 = Tr(id)
    strip.Cells(1, 1).Font.Bold = True
    strip.Cells(1, 1).Font.Size = 14
    strip.Cells(1, 1).Font.Color = vbWhite
    strip.Cells(1, 1).Interior.Color = RGB(19, 51, 79)
    strip.Cells(2, 1).Value2 = Tr("output.source") & " / " & WorkTag(ws, "Family")
    strip.Cells(3, 1).Value2 = Tr("output.working") & " / " & ws.Name
    strip.Cells(4, 1).Value2 = IIf(live, Tr("output.live"), Tr("output.snapshot"))
    ws.Hyperlinks.Add Anchor:=strip.Cells(5, 1), Address:="", SubAddress:="'" & Replace(ws.Name, "'", "''") & "'!" & inputs.Cells(1, 1).Address, TextToDisplay:=Tr("output.back_source")
    If live Then
        strip.ColumnWidth = 38
        strip.Cells(1, 1).ShrinkToFit = True
    Else
        strip.Rows.AutoFit
    End If
    Set StyleOutput = strip.Cells(1, 1)
End Function

Public Sub ShowOutput(ByVal anchor As Range, ByVal owner As Workbook)
    On Error GoTo unavailable
    If Not (Application.ActiveWorkbook Is owner) Then Exit Sub
    If Not (anchor.Parent.Parent Is owner) Then Exit Sub
    If anchor.Parent.Visible <> xlSheetVisible Or Len(WorkTag(anchor.Parent, "Run")) = 0 Then Exit Sub
    If anchor.EntireColumn.Hidden Or anchor.EntireRow.Hidden Then Exit Sub
    Application.Goto Reference:=anchor, Scroll:=True
    Exit Sub
unavailable:
    Audit "report", "navigation", Err.Number, 0
End Sub

Public Sub ValidationRedraw()
    Dim ws As Worksheet
    Set ws = Application.ActiveSheet
    Require Len(ws.Parent.Path) = 0 And ws.Name = "A_01" And WorkTag(ws, "Mode") = "fish", "Synthetic fishbone only"
    Require ws.Parent.Names("_ETValidation").RefersTo = "=146438", "Validation marker"
    Require ws.Range("G1").Value2 = "6M" And ws.Range("H2").Value2 = ws.Range("B2").Value2, "Fishbone fixture"
    DrawFish ws, 2, 7
End Sub
