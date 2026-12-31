Option Explicit
Private Function ProdDefaults(ByVal task As String) As String
    Select Case task
    Case "J01": ProdDefaults = "{""style"": ""navy""}"
    Case "J02": ProdDefaults = "{""mode"": ""fit""}"
    Case "J03": ProdDefaults = "{""mode"": ""fit""}"
    Case "J04": ProdDefaults = "{""mode"": ""landscape"", ""margin"": 18}"
    Case "J05": ProdDefaults = "{""mode"": ""vertical""}"
    Case "J06": ProdDefaults = "{""mode"": ""transpose""}"
    Case "J07": ProdDefaults = "{""mode"": ""rows"", ""interval"": 2, ""count"": 1}"
    Case "J08": ProdDefaults = "{""mode"": ""filter"", ""conditions"": [[""Status"", ""="", ""NG""], [""Qty"", "">"", 2]]}"
    Case "J09": ProdDefaults = "{""sheet"": ""A"", ""cell"": ""A1""}"
    Case "J10": ProdDefaults = "{""old"": ""A1"", ""new"": ""B1""}"
    Case "J11": ProdDefaults = "{""prefix"": ""P-"", ""start"": 1, ""step"": 1, ""width"": 3, ""group"": false}"
    Case "J12": ProdDefaults = "{}"
    Case "J13": ProdDefaults = "{""mode"": ""linear""}"
    Case "J14": ProdDefaults = "{""mode"": ""add"", ""text"": ""OK""}"
    Case "J15": ProdDefaults = "{""mode"": ""list"", ""scope"": ""copy"", ""name"": """", ""reference"": """"}"
    Case "J16": ProdDefaults = "{""threshold"": 5}"
    Case "J17": ProdDefaults = "{""width"": 420, ""height"": 250}"
    Case "J18": ProdDefaults = "{""find"": ""NG""}"
    Case "J19": ProdDefaults = "{""includeSubfolders"": false}"
    Case "J20": ProdDefaults = "{""scope"": ""workbook""}"
    Case "J21": ProdDefaults = "{""mode"": ""multiply"", ""columns"": [""B"", ""C""]}"
    Case "J22": ProdDefaults = "{""from"": ""mm"", ""to"": ""in"", ""precision"": 4}"
    Case "J23": ProdDefaults = "{""mode"": ""apply"", ""name"": ""Default""}"
    Case "J24": ProdDefaults = "{""mode"": ""add"", ""text"": ""DRAFT""}"
    Case "J25": ProdDefaults = "{""section"": """"}"
    Case "J26": ProdDefaults = "{""mode"": ""inspect""}"
    Case "J27": ProdDefaults = "{""mode"": ""count"", ""holidays"": [], ""weekend"": ""0000011""}"
    Case "J28": ProdDefaults = "{""find"": ""GRR""}"
    Case "J29": ProdDefaults = "{""mode"": ""integer"", ""min"": 1, ""max"": 3, ""count"": 3, ""unique"": true, ""sort"": ""asc"", ""seed"": 12345}"
    End Select
End Function
Public Function ExtraActions(ByVal key As String) As String
    Select Case key
    Case "A17": ExtraActions = "J01 Auto Format Table | J16 Conditional Format Manager | J23 Custom Table Templates"
    Case "A18": ExtraActions = "J02 Image Manager | J03 Resize & Align Images | J24 Watermark & Stamp"
    Case "B17": ExtraActions = "J04 Batch Print Setup"
    Case "A19": ExtraActions = "J05 Copy Multiple Ranges"
    Case "A20": ExtraActions = "J06 Paste Special Plus"
    Case "A21": ExtraActions = "J07 Insert Rows / Columns"
    Case "A01": ExtraActions = "J08 Conditional Row Manager"
    Case "A02": ExtraActions = "J08 Conditional Row Manager"
    Case "B18": ExtraActions = "J09 Hyperlink Manager"
    Case "A12": ExtraActions = "J10 Formula Token Replace | J18 Find Across Workbooks"
    Case "C10": ExtraActions = "J10 Formula Token Replace"
    Case "A22": ExtraActions = "J11 Advanced Numbering"
    Case "A23": ExtraActions = "J12 Cross Join"
    Case "A09": ExtraActions = "J13 Advanced Fill"
    Case "A24": ExtraActions = "J14 Batch Notes"
    Case "C13": ExtraActions = "J15 Named Range Manager"
    Case "D16": ExtraActions = "J17 Chart Style Manager"
    Case "B19": ExtraActions = "J19 File & Folder Inventory"
    Case "C12": ExtraActions = "J20 Workbook Statistics"
    Case "C14": ExtraActions = "J21 Formula Generator"
    Case "A25": ExtraActions = "J22 Unit Conversion"
    Case "B09": ExtraActions = "J25 Table of Contents"
    Case "B14": ExtraActions = "J26 Sheet Protection Manager"
    Case "A26": ExtraActions = "J27 Working Day Calculator"
    Case "I17": ExtraActions = "J28 Multilingual Glossary"
    Case "A27": ExtraActions = "J29 Advanced Random Generator"
    End Select
End Function
Private Function ProdData(ByVal area As Range) As Variant
    Dim one(1 To 1, 1 To 1) As Variant, values As Variant, i As Long, j As Long
    If area.CountLarge = 1 Then
        If Not IsError(area.Value2) Then one(1, 1) = area.Value2
        ProdData = one
    Else
        values = area.Value2
        For i = 1 To UBound(values)
            For j = 1 To UBound(values, 2)
                If IsError(values(i, j)) Then
                    Require area.Cells(i, j).HasFormula, "Cell error"
                    values(i, j) = Empty
                End If
            Next
        Next
        ProdData = values
    End If
End Function

Public Sub ProductivityRun(ByVal src As Range, ByVal key As String, ByVal supplied As String, ByVal testing As Boolean, ByRef dest As Worksheet)
    Dim task As String, choices As String, text As String, hint As String, preview As String, mode As String
    Dim opt As Dictionary, q As New Dictionary, plan As Dictionary, parts As New Collection, rows As Collection
    Dim anchor As Worksheet, area As Range, zone As Range, cell As Range, item As Variant, row As Variant
    Dim data() As Variant, r As Long, c As Long, total As Double, folder As String, found As New Collection
    Dim addr As String, target As Worksheet, password As String, title As String
    Dim refs As Dictionary, entry As Variant, formulaMode As String, hadError As Boolean
    Dim styleKey As String, lhs As String, rhs As String, localKey As String, prior As Range, revised As Range, localCopy As Name
    Set anchor = src.Parent
    choices = ExtraActions(key)
    Require Len(choices) > 0, "Unknown tool"
    task = Left$(choices, 3)
    If testing Then
        If Len(supplied) Then
            task = Left$(supplied, 3)
            text = Mid$(supplied, 5)
        End If
    ElseIf InStr(choices, "|") Then
        task = UCase$(Trim$(Dialog(key, choices, task, True)))
    End If
    Require task Like "J##" And InStr(choices, task & " ") > 0, "Invalid task"
    title = Split(Mid$(choices, InStr(choices, task)), "|")(0)
    If Len(text) = 0 Then text = ProdDefaults(task)
    hint = Tr("ET." & task)
    title = Tr("ETTitle." & task)
    If task = "J29" Then hint = "integer, decimal, normal, truncated, ranges, discrete, date, time, text, shuffle"
    If Not testing And task = "J29" Then
        text = RandomOptions(title)
    ElseIf Not testing And text <> "{}" Then
        text = Dialog(title, hint, text, True)
    End If
    Set opt = JsonConverter.ParseJson(text)
    If opt.Exists("mode") Then mode = opt("mode")
    If task = "J29" Then Require Len(mode) > 0 And InStr("|integer|decimal|normal|truncated|ranges|discrete|date|time|text|shuffle|", "|" & mode & "|") > 0, "Random mode"
    If task = "J27" Or (task = "J29" And mode = "date") Then Require Not anchor.Parent.Date1904, "Use the 1900 calendar"
    If task = "J18" Then Require Len(Trim$(opt("find"))) > 0, "Supply search text"
    If task = "J26" Then Require opt.Count = 1 And opt.Exists("mode"), "Password prompt only"
    Require src.Areas.Count <= 64, "Too many areas"
    If task = "J06" Then
        If mode = "skip blanks" Then
            Require src.Areas.Count = 2, "Select source and target"
        Else
            Require src.Areas.Count = 1, "Select one source"
        End If
    End If
    If task <> "J05" And task <> "J06" Then Require src.Areas.Count = 1, "Select one area"
    For Each area In src.Areas
        total = total + area.CountLarge
        Require total <= 100000 And area.MergeCells = False, "Select unmerged cells within budget"
        If Application.WorksheetFunction.CountBlank(area) < area.CountLarge Then
            If IsNull(area.HasFormula) Or area.HasFormula Then
                If InStr("|J01|J10|J13|J16|J23|J04|J20|J25|J15|J28|J26|J06|", "|" & task & "|") = 0 Then Err.Raise 5, , "Select fixed data"
            End If
        End If
        parts.Add ProdData(area)
    Next
    Set area = src.Areas(1)
    q.Add "op", "productivity"
    q.Add "task", task
    q.Add "settings", opt
    q.Add "parts", parts
    q.Add "data", ProdData(area)
    If task = "J10" Or task = "J01" Or task = "J13" Or task = "J16" Or task = "J23" Or task = "J04" Then
        If IsNull(area.HasFormula) Or area.HasFormula Then
            Require area.Row = 1 And area.Column = 1, "Formula input must start at A1"
            If task = "J10" Then
                Set refs = LocalReferences(area, "replace", CStr(opt("old")), CStr(opt("new")))
            Else
                Set refs = LocalReferences(area, "keep")
            End If
            Require refs("unresolved").Count = 0, "Unsupported formula or dependency"
        End If
    End If
    If task = "J10" Then Require Not refs Is Nothing, "Select formulas"
    If task = "J23" Then
        Require mode = "save" Or mode = "apply", "Style mode"
        styleKey = "ProductivityStyle"
        If opt.Exists("name") Then
            Require Len(opt("name")) > 0 And Len(opt("name")) <= 48 And Not opt("name") Like "*[!a-zA-Z0-9_-]*", "Style name"
            If LCase$(opt("name")) <> "default" Then styleKey = styleKey & "_" & opt("name")
        End If
    End If
    Set plan = Answer(q)
    Set rows = plan("rows")
    Select Case task
    Case "J02", "J18", "J19"
        If testing Then
            folder = Home("Input")
        Else
            folder = PickFolder()
        End If
        ProdFiles folder, task, opt, found
        If task <> "J02" Then Set rows = found
    Case "J09"
        Set target = anchor.Parent.Worksheets(CStr(opt("sheet")))
        Require CStr(opt("cell")) Like "[A-Z]#*" And Len(opt("cell")) < 12, "Invalid link"
        For r = 2 To Len(opt("cell"))
            Require Mid$(opt("cell"), r, 1) Like "#", "Invalid row"
        Next
        addr = "'" & Replace(target.Name, "'", "''") & "'!" & target.Range(opt("cell")).Address
    Case "J15", "J20", "J25", "J26", "J28"
        If task = "J15" And mode = "edit" Then
            Require opt("scope") = "copy" And area.Row = 1 And area.Column = 1 And area.HasFormula = False, "Select fixed data from A1"
            localKey = CStr(opt("name"))
            Require Len(localKey) <= 128 And localKey Like "[a-zA-Z]*" And Not localKey Like "*[!a-zA-Z0-9_]*", "Local name"
            Dim nm As Name, hits As Long, shortKey As String, expr As String
            For Each nm In anchor.Parent.Names
                shortKey = Mid$(nm.Name, InStrRev(nm.Name, "!") + 1)
                If StrComp(shortKey, localKey, vbTextCompare) = 0 Then
                    hits = hits + 1
                    Require nm.Visible And InStr(nm.Name, "!") > 0, "Global or hidden name"
                    expr = Replace(nm.RefersTo, "'", "")
                    Require StrComp(Left$(expr, Len(anchor.Name) + 2), "=" & anchor.Name & "!", vbTextCompare) = 0, "Local static reference only"
                    Set prior = SafeLocal(area, Mid$(expr, Len(anchor.Name) + 3))
                    Require StrComp(Replace(nm.Name, "'", ""), anchor.Name & "!" & localKey, vbTextCompare) = 0, "Other sheet"
                End If
            Next
            Require hits = 1, "Select one existing local name"
            Set revised = SafeLocal(area, CStr(opt("reference")))
            Require revised.Address <> prior.Address, "Choose a new reference"
            preview = localKey & " " & prior.Address & " -> " & revised.Address & vbCrLf
        Else
            If task = "J15" Then Require mode = "list", "Name action"
            Set rows = ProdReport(anchor, task, opt)
        End If
    Case "J17"
        Require anchor.ChartObjects.Count > 0 And anchor.ChartObjects.Count <= 20, "Select a sheet with charts"
    Case "J21"
        Require area.Columns.Count >= 3 And area.Rows.Count > 1 And area.Column = 1 And area.Row = 1, "Select table starting at A1"
        Require area.Columns.Count < 16384, "No space for result"
        If Not opt.Exists("columns") Then Set opt("columns") = JsonConverter.ParseJson("[""B"",""C""]")
        Require opt("columns").Count = 2, "Map two columns"
        lhs = UCase$(opt("columns")(1))
        rhs = UCase$(opt("columns")(2))
        Require Len(lhs) >= 1 And Len(lhs) <= 3 And Not lhs Like "*[!A-Z]*", "Invalid column"
        Require Len(rhs) >= 1 And Len(rhs) <= 3 And Not rhs Like "*[!A-Z]*", "Invalid column"
        Require lhs <> rhs And anchor.Range(lhs & "1").Column <= area.Columns.Count And anchor.Range(rhs & "1").Column <= area.Columns.Count, "Column outside selection"
        Require mode = "multiply" Or mode = "sum", "Unsupported formula"
    Case "J14"
        Require area.CountLarge <= 500, "Notes limit"
        If mode = "export" Then
            Set rows = New Collection
            For Each cell In area
                If Not cell.Comment Is Nothing Then rows.Add ProdRow(Array(cell.Address, cell.Comment.Text))
            Next
        Else
            Require (mode = "add" Or mode = "replace") And Len(opt("text")) <= 1000, "Invalid note"
        End If
    End Select
    Require rows.Count > 0, "No results"
    Require rows.Count * CDbl(rows(1).Count) <= 100000 And rows(1).Count <= 16384, "Output capacity"
    ReDim data(1 To rows.Count, 1 To rows(1).Count)
    For r = 1 To rows.Count
        Require rows(r).Count = UBound(data, 2), "Row width"
        For c = 1 To rows(r).Count
            item = rows(r)(c)
            If Not IsNull(item) Then data(r, c) = item
            If (r <= 8 And c <= 6) Or (task = "J29" And rows.Count <= 100 And rows(1).Count <= 6) Then preview = preview & Left$(CStr(data(r, c)), 60) & vbTab
        Next
        If r <= 8 Or (task = "J29" And rows.Count <= 100 And rows(1).Count <= 6) Then preview = preview & vbCrLf
    Next
    If Not refs Is Nothing Then
        For Each entry In refs("formulas")
            If Len(preview) < 1200 Then preview = preview & vbCrLf & entry(3)
        Next
    End If
    If task = "J02" Then
        Dim catalog As New Dictionary, matched As Long
        For Each item In found
            Require Not catalog.Exists(FS.GetBaseName(item)), "Duplicate image stem"
            catalog.Add FS.GetBaseName(item), True
        Next
        For Each cell In area.Columns(1).Cells
            If catalog.Exists(CStr(cell.Value2)) Then matched = matched + 1
        Next
        Require matched > 0 And matched <= 256, "Image match limit"
        preview = preview & matched & " matched / " & (area.Rows.Count - matched) & " unmatched"
    End If
    If task = "J16" Then preview = preview & area.FormatConditions.Count & " source rules retained on original"
    If task = "J09" Then preview = preview & addr
    If task = "J17" Then
        Require opt("width") >= 80 And opt("width") <= 1200 And opt("height") >= 60 And opt("height") <= 800, "Chart dimensions"
        preview = preview & anchor.ChartObjects.Count & " charts"
    End If
    If task = "J14" Then preview = preview & anchor.Comments.Count & " existing sheet notes"
    If task = "J21" Then preview = preview & MappedFormula(mode, lhs, rhs, 2)
    If task = "J29" Then preview = plan("info") & vbCrLf & preview
    If Not testing Then ProdPreview title, rows.Count & " x " & rows(1).Count & "  " & plan("info"), preview & vbCrLf & text
    If task = "J24" And mode = "remove" Then
        Require Len(WorkTag(anchor, "Run")) > 0, "Working copy required"
        For Each item In anchor.Shapes
            If item.AlternativeText = "EngTools.Stamp." & WorkTag(anchor, "Run") Then
                Require item.Type = msoTextBox, "Stamp mismatch"
                item.Delete
                Exit Sub
            End If
        Next
        Err.Raise 5, , "No owned stamp"
    End If
    If task = "J23" And mode = "save" Then
        SaveStyle area, styleKey
        Exit Sub
    End If
    If task = "J26" And mode <> "inspect" Then
        Require Len(WorkTag(anchor, "Run")) > 0 And Len(WorkTag(anchor, "FamilyID")) > 0, "Working sheets only"
        Require mode = "protect" Or mode = "unprotect", "Protection mode"
        Require Not testing, "Interactive credentials required"
        password = AskSecret()
        If mode = "protect" Then
            Require Not anchor.ProtectContents, "Already protected"
            anchor.Protect Password:=password
        Else
            Require anchor.ProtectContents, "Not protected"
            anchor.Unprotect Password:=password
        End If
        password = vbNullString
        Exit Sub
    End If
    If task = "J08" And mode = "select" Then
        For Each item In plan("hits")
            If zone Is Nothing Then
                Set zone = area.Rows(CLng(item))
            Else
                Set zone = Application.Union(zone, area.Rows(CLng(item)))
            End If
        Next
        zone.Select
        Exit Sub
    End If
    Application.ScreenUpdating = False
    StartWork anchor, dest
    dest.CustomProperties.Add "EngTools1Mode", task
    Set zone = dest.Cells(1, 1).Resize(rows.Count, rows(1).Count)
    dest.CustomProperties.Add "EngTools1Data", zone.Address
    zone.NumberFormat = "@"
    zone.Value2 = data
    Require zone.HasFormula = False, "Unexpected formula"
    zone.NumberFormat = "General"
    If Not refs Is Nothing Then
        For Each entry In refs("formulas")
            dest.Cells(entry(1), entry(2)).Formula = entry(3)
        Next
    End If
    If plan.Exists("format") Then zone.NumberFormat = plan("format")
    Select Case task
    Case "J01"
        zone.Borders.LineStyle = xlContinuous
        Require opt("style") = "navy" Or opt("style") = "teal", "Table style"
        zone.Rows(1).Interior.Color = IIf(opt("style") = "teal", RGB(0, 117, 112), RGB(13, 58, 81))
        zone.Rows(1).Font.Color = vbWhite
        zone.Rows(1).Font.Bold = True
    Case "J02", "J03", "J24"
        ProdPictures area, dest, found, task, opt
    Case "J04"
        Require mode = "landscape" Or mode = "portrait", "Orientation"
        With dest.PageSetup
            .Orientation = IIf(mode = "landscape", xlLandscape, xlPortrait)
            .PrintArea = zone.Address
            .Zoom = False
            .FitToPagesWide = 1
            .FitToPagesTall = False
            .LeftMargin = CDbl(opt("margin"))
            .RightMargin = .LeftMargin
        End With
    Case "J23"
        ApplyStyle zone, styleKey
    Case "J06"
        If mode = "formats" Then
            For Each cell In area
                With zone.Cells(cell.Row - area.Row + 1, cell.Column - area.Column + 1)
                    .NumberFormat = cell.NumberFormat
                    .Interior.Color = cell.Interior.Color
                    .Font.Bold = cell.Font.Bold
                    .Font.Color = cell.Font.Color
                End With
            Next
        End If
    Case "J09"
        For Each cell In zone.Columns(1).Cells
            If Len(cell.Value2) Then dest.Hyperlinks.Add cell, "", addr
        Next
    Case "J14"
        If mode <> "export" Then
            For Each cell In area
                Set target = dest
                If cell.CommentThreaded Is Nothing Then
                    If mode = "add" And Not cell.Comment Is Nothing Then
                        zone.Cells(cell.Row - area.Row + 1, cell.Column - area.Column + 1).AddComment cell.Comment.Text
                    Else
                        zone.Cells(cell.Row - area.Row + 1, cell.Column - area.Column + 1).AddComment CStr(opt("text"))
                    End If
                End If
            Next
        End If
    Case "J15"
        If mode = "edit" Then
            Set localCopy = dest.Names.Add(Name:="'" & Replace(dest.Name, "'", "''") & "'!" & localKey, RefersTo:="='" & Replace(dest.Name, "'", "''") & "'!" & prior.Address)
            localCopy.RefersTo = "='" & Replace(dest.Name, "'", "''") & "'!" & revised.Address
            Require localCopy.RefersToRange.Address = revised.Address, "Name edit failed"
        End If
    Case "J16"
        Require IsNumeric(opt("threshold")), "Numeric threshold"
        zone.FormatConditions.Add(xlCellValue, xlGreater, Trim$(Str$(CDbl(opt("threshold"))))).Interior.Color = RGB(254, 210, 120)
    Case "J17"
        ProdCharts anchor, dest, opt
    Case "J21"
        For r = 2 To rows.Count
            dest.Cells(r, zone.Columns.Count + 1).Formula = MappedFormula(mode, lhs, rhs, r)
        Next
    Case "J25"
        For r = 2 To rows.Count
            dest.Hyperlinks.Add zone.Cells(r, 1), "", "'" & Replace(data(r, 1), "'", "''") & "'!A1"
        Next
    Case "J29"
        dest.Cells(1, zone.Columns.Count + 2).NumberFormat = "@"
        dest.Cells(1, zone.Columns.Count + 2).Value2 = plan("info") & " " & text
    End Select
    If task <> "J02" And task <> "J03" And task <> "J23" Then zone.Columns.AutoFit
End Sub

Private Function ProdRow(ByVal values As Variant) As Collection
    Dim line As New Collection, v As Variant
    For Each v In values
        line.Add v
    Next
    Set ProdRow = line
End Function
Private Sub ProdFiles(ByVal path As String, ByVal task As String, ByVal opt As Dictionary, ByVal found As Collection)
    Dim root As Object, file As Object, ext As String, n As Long, bytes As Double, observed As Double
    Dim payload As Dictionary, line As Variant, value As Variant, r As Long, c As Long
    Set root = FS.GetFolder(path)
    Call Require((root.Attributes And 1024) = 0, "Folder links unsupported")
    If task = "J19" Then
        Dim recursive As Boolean, folders As Long
        If opt.Exists("includeSubfolders") Then
            Require VarType(opt("includeSubfolders")) = vbBoolean, "Boolean required"
            recursive = opt("includeSubfolders")
        End If
        InventoryTree root, recursive, 0, n, folders, found
        Require found.Count > 0, "No matches"
        Exit Sub
    End If
    For Each file In root.Files
        n = n + 1
        Require n <= 256, "File limit"
        If (file.Attributes And 1024) = 0 Then
            ext = LCase$(FS.GetExtensionName(file.Name))
            If task = "J19" Then
                found.Add ProdRow(Array(file.Name, ext, CDbl(file.Size), file.Path))
            Else
                observed = CDbl(file.Size)
                bytes = bytes + observed
                Require bytes <= 32000000, "Input budget"
                If task = "J02" Then
                    If ext = "png" Or ext = "jpeg" Or ext = "jpg" Then found.Add file.Path
                ElseIf ext = "xlsx" Or ext = "csv" Then
                    Set payload = ReadOne(file, CLng(observed))
                    Require Not payload.Exists("error"), "Cannot read workbook"
                    r = 0
                    For Each line In payload("rows")
                        r = r + 1
                        c = 0
                        For Each value In line
                            c = c + 1
                            If Not IsNull(value) Then
                                If InStr(1, CStr(value), CStr(opt("find")), vbTextCompare) Then found.Add ProdRow(Array(file.Name, r, c, value))
                                Require found.Count <= 10000, "Match limit"
                            End If
                        Next
                    Next
                End If
            End If
        End If
    Next
    Require found.Count > 0, "No matches"
End Sub

Private Function ProdReport(ByVal anchor As Worksheet, ByVal task As String, ByVal opt As Dictionary) As Collection
    Dim lines As New Collection, ws As Worksheet, nm As Name, cell As Range, shape As Shape
    Dim formulas As Long, images As Long, links As Long, budget As Double, item As Variant
    Select Case task
    Case "J15"
        lines.Add ProdRow(Array("Name", "Reference", "Status", "Scope"))
        For Each nm In anchor.Parent.Names
            If nm.Visible Then lines.Add ProdRow(Array(nm.Name, nm.RefersTo, IIf(InStr(nm.RefersTo, "#REF!"), "Broken", "Check"), IIf(InStr(nm.Name, "!") > 0, "Sheet", "Workbook")))
            Require lines.Count <= 5000, "Name limit"
        Next
    Case "J20"
        Dim sheetCount As Long, scope As String
        scope = "workbook"
        If opt.Exists("scope") Then scope = opt("scope")
        Require scope = "workbook" Or scope = "sheet", "Statistics scope"
        For Each ws In anchor.Parent.Worksheets
            If scope = "sheet" And Not ws Is anchor Then GoTo skipSheet
            sheetCount = sheetCount + 1
            budget = budget + ws.UsedRange.CountLarge
            Require budget <= 100000, "Statistics limit"
            For Each cell In ws.UsedRange
                If cell.HasFormula Then formulas = formulas + 1
            Next
            For Each shape In ws.Shapes
                If shape.Type = msoPicture Then images = images + 1
            Next
            links = links + ws.Hyperlinks.Count
skipSheet:
        Next
        lines.Add ProdRow(Array("Worksheets", "Formulas", "Pictures", "Hyperlinks"))
        lines.Add ProdRow(Array(sheetCount, formulas, images, links))
    Case "J25"
        lines.Add ProdRow(Array("Sheet", "Section"))
        For Each ws In anchor.Parent.Worksheets
            If ws.Visible = xlSheetVisible Then lines.Add ProdRow(Array(ws.Name, CStr(opt("section"))))
        Next
    Case "J26"
        Require Not opt.Exists("password"), "Use separate password prompt"
        For Each ws In anchor.Parent.Worksheets
            lines.Add ProdRow(Array(ws.Name, ws.ProtectContents))
        Next
    Case "J28"
        For Each item In JsonConverter.ParseJson(Asset("Catalog")).Items
            If InStr(1, item("Search"), CStr(opt("find")), vbTextCompare) Then lines.Add ProdRow(Array(item("Title")(1), item("Title")(2), item("Title")(3), item("Guide")(1)))
        Next
    End Select
    Set ProdReport = lines
End Function

Private Sub ProdPictures(ByVal src As Range, ByVal dest As Worksheet, ByVal paths As Collection, ByVal task As String, ByVal opt As Dictionary)
    Dim pic As Shape, obj As Shape, cell As Range, path As Variant, seen As New Dictionary, box As Range
    If task = "J24" Then
        Require opt("mode") = "add", "Add a stamp to a new copy"
        Set pic = dest.Shapes.AddTextbox(msoTextOrientationHorizontal, 24, 30, 240, 55)
        pic.AlternativeText = "EngTools.Stamp." & WorkTag(dest, "Run")
        pic.TextFrame2.TextRange.Text = CStr(opt("text"))
        pic.TextFrame2.TextRange.Font.Size = 28
        Exit Sub
    End If
    If task = "J02" Then
        For Each path In paths
            Require Not seen.Exists(FS.GetBaseName(path)), "Duplicate image key"
            seen.Add FS.GetBaseName(path), path
        Next
        For Each cell In src.Columns(1).Cells
            If seen.Exists(CStr(cell.Value2)) Then
                Set box = dest.Cells(cell.Row - src.Row + 1, src.Columns.Count + 1)
                box.RowHeight = 80
                box.ColumnWidth = 16
                Set pic = dest.Shapes.AddPicture(seen(CStr(cell.Value2)), msoFalse, msoTrue, box.Left, box.Top, -1, -1)
                FitImage pic, box
            End If
        Next
    Else
        For Each obj In src.Parent.Shapes
            If obj.Type = msoPicture Then
                If Not Application.Intersect(src, obj.TopLeftCell) Is Nothing Then
                    src.Parent.Activate
                    obj.Copy
                    dest.Activate
                    dest.Paste
                    Set pic = dest.Shapes(dest.Shapes.Count)
                    Set box = dest.Cells(obj.TopLeftCell.Row - src.Row + 1, obj.TopLeftCell.Column - src.Column + 1)
                    If opt("mode") = "align" Then
                        pic.Left = box.Left
                        pic.Top = box.Top
                    Else
                        FitImage pic, box
                    End If
                End If
            End If
        Next
    End If
    Require dest.Shapes.Count > 0, "No images matched"
End Sub
Private Sub FitImage(ByVal pic As Shape, ByVal box As Range)
    pic.LockAspectRatio = msoTrue
    pic.Width = box.Width
    If pic.Height > box.Height Then pic.Height = box.Height
    pic.Left = box.Left + (box.Width - pic.Width) / 2
    pic.Top = box.Top + (box.Height - pic.Height) / 2
End Sub
Private Sub ProdCharts(ByVal anchor As Worksheet, ByVal dest As Worksheet, ByVal opt As Dictionary)
    Dim chart As ChartObject, obj As ChartObject, y As Double
    For Each chart In anchor.ChartObjects
        anchor.Activate
        chart.Activate
        CopyOwnedChart chart, False
        dest.Activate
        dest.Paste
        Set obj = dest.ChartObjects(dest.ChartObjects.Count)
        obj.Width = CDbl(opt("width"))
        obj.Height = CDbl(opt("height"))
        obj.Top = y
        obj.Left = dest.UsedRange.Width + 12
        obj.Chart.ChartArea.Font.Size = 10
        If obj.Chart.HasLegend Then obj.Chart.Legend.Position = xlLegendPositionBottom
        y = y + obj.Height + 8
    Next
End Sub
Private Function AskSecret() As String
    Dim f As New RunForm
    f.Caption = Tr("ETTitle.J26")
    f.Hint.Caption = Tr("ETSecretHint")
    f.OptionsBox.MultiLine = False
    f.OptionsBox.Height = 22
    f.OptionsBox.PasswordChar = "*"
    f.Confirm.Caption = Tr("ETApply")
    f.Dismiss.Caption = Tr("Cancel")
    f.Dismiss.Cancel = True
    f.Show vbModal
    If f.Accepted Then AskSecret = f.OptionsBox.Value
    f.OptionsBox.Value = ""
    Unload f
    If Len(AskSecret) = 0 Then Err.Raise 18
End Function
Private Function RandomOptions(ByVal title As String) As String
    Dim f As New RunForm, v As Variant, options As Dictionary
    f.Caption = title
    f.Hint.Caption = Tr("ETRandomHint")
    f.ModeChoice.Visible = True
    f.ModeChoice.Style = fmStyleDropDownList
    f.UniqueValues.Visible = True
    f.UniqueValues.Caption = Tr("ETUnique")
    f.OptionsBox.Top = 78
    f.OptionsBox.Height = 250
    For Each v In Split("integer decimal normal truncated ranges discrete date time text shuffle")
        f.ModeChoice.AddItem v
    Next
    f.ModeChoice.ListIndex = 0
    f.Confirm.Caption = Tr("Preview")
    f.Dismiss.Caption = Tr("Cancel")
    f.Dismiss.Cancel = True
    f.ModeChoice.TabIndex = 0
    f.OptionsBox.TabIndex = 1
    f.UniqueValues.TabIndex = 2
    f.Confirm.TabIndex = 3
    f.Dismiss.TabIndex = 4
    f.Show vbModal
    If Not f.Accepted Then
        Unload f
        Err.Raise 18
    End If
    Set options = JsonConverter.ParseJson(CStr(f.OptionsBox.Value))
    Require options("mode") = f.ModeChoice.Value, "Choose the mode from the list"
    options("unique") = CBool(f.UniqueValues.Value)
    RandomOptions = JsonConverter.ConvertToJson(options)
    Unload f
End Function

Private Sub ProdPreview(ByVal title As String, ByVal info As String, ByVal details As String)
    Dim f As New RunForm, line As Variant, accepted As Boolean
    f.Caption = title
    f.Hint.Caption = info
    f.Hint.ControlTipText = info
    f.OptionsBox.Visible = False
    f.PreviewList.Visible = True
    f.PreviewList.Font.Size = 10
    For Each line In Split(Replace(details, vbCrLf, vbLf), vbLf)
        Do While Len(line) > 56
            f.PreviewList.AddItem Left$(line, 56)
            line = Mid$(line, 57)
        Loop
        f.PreviewList.AddItem CStr(line)
    Next
    f.PreviewList.TabIndex = 0
    f.Confirm.TabIndex = 1
    f.Dismiss.TabIndex = 2
    f.Confirm.Caption = Tr("ETApply")
    f.Dismiss.Caption = Tr("Cancel")
    f.Dismiss.Cancel = True
    f.Show vbModal
    accepted = f.Accepted
    Unload f
    If Not accepted Then Err.Raise 18
End Sub

Private Sub SaveStyle(ByVal area As Range, ByVal styleKey As String)
    Dim col As Range, rules As New Collection
    Require area.Columns.Count <= 128, "Template size"
    For Each col In area.Columns
        With col.Cells(1, 1)
            rules.Add Array(.Interior.Color, .Font.Color, .Font.Bold, .ColumnWidth)
        End With
    Next
    SavePreference styleKey, JsonConverter.ConvertToJson(rules)
End Sub

Private Sub ApplyStyle(ByVal zone As Range, ByVal styleKey As String)
    Dim rules As Collection, key As Long, raw As String
    raw = Preference(styleKey)
    Require Len(raw) > 0 And Len(raw) < 16000, "Save a style first"
    Set rules = JsonConverter.ParseJson(raw)
    Require rules.Count = zone.Columns.Count, "Template column count"
    For key = 1 To rules.Count
        With zone.Cells(1, key)
            .Interior.Color = CLng(rules(key)(1))
            .Font.Color = CLng(rules(key)(2))
            .Font.Bold = CBool(rules(key)(3))
            .ColumnWidth = CDbl(rules(key)(4))
        End With
    Next
End Sub

Private Function SafeLocal(ByVal area As Range, ByVal expr As String) As Range
    Dim target As Range
    Require Len(expr) > 0 And Len(expr) <= 32 And Not expr Like "*[!A-Za-z0-9$:]*", "Static address only"
    Set target = area.Parent.Range(expr)
    Require UCase$(Replace(expr, "$", "")) = target.Address(False, False), "A1 reference only"
    Require target.Row + target.Rows.Count - 1 <= area.Rows.Count And target.Column + target.Columns.Count - 1 <= area.Columns.Count, "Outside copied range"
    Set SafeLocal = target
End Function

Private Function MappedFormula(ByVal mode As String, ByVal lhs As String, ByVal rhs As String, ByVal r As Long) As String
    MappedFormula = IIf(mode = "sum", "=SUM(" & lhs & r & "," & rhs & r & ")", "=" & lhs & r & "*" & rhs & r)
End Function

Private Sub InventoryTree(ByVal root As Object, ByVal recursive As Boolean, ByVal depth As Long, ByRef n As Long, ByRef folders As Long, ByVal found As Collection)
    Dim child As Object, file As Object
    folders = folders + 1
    Require folders <= 256 And depth <= 8, "Folder limit"
    For Each file In root.Files
        n = n + 1
        Require n <= 256, "File limit"
        If (file.Attributes And 1024) = 0 Then found.Add ProdRow(Array(file.Name, LCase$(FS.GetExtensionName(file.Name)), CDbl(file.Size), file.Path))
    Next
    If recursive Then
        For Each child In root.SubFolders
            If (child.Attributes And 1024) = 0 Then InventoryTree child, True, depth + 1, n, folders, found
        Next
    End If
End Sub

Public Sub PrintBatch(ByVal src As Range, ByVal selected As Object, ByVal supplied As String, ByVal testing As Boolean, ByRef jump As Range)
    Dim originals As New Collection, copies As New Collection, obj As Object, ws As Worksheet, created As Worksheet
    Dim text As String, listing As String, code As Long, reason As String
    Require selected.Count <= 32 And src.Areas.Count = 1 And src.CountLarge * selected.Count <= 100000, "Batch limit"
    For Each obj In selected
        Require TypeOf obj Is Worksheet, "Select worksheets"
        Require Not obj.ProtectContents, "Protected sheet"
        originals.Add obj
        listing = listing & obj.Name & " " & src.Address & vbCrLf
    Next
    text = ProdDefaults("J04")
    If testing Then
        If Len(supplied) Then
            Require Left$(supplied, 4) = "J04|", "Print only"
            text = Mid$(supplied, 5)
        End If
    Else
        text = Dialog(Tr("ETTitle.J04"), Tr("ET.J04"), text, True)
        ProdPreview Tr("ETTitle.J04"), text, listing
    End If
    src.Parent.Select Replace:=True
    Require ActiveWindow.SelectedSheets.Count = 1, "Ungroup sheets"
    On Error GoTo failed
    For Each ws In originals
        Set created = Nothing
        ProductivityRun ws.Range(src.Address), "B17", "J04|" & text, True, created
        copies.Add created
        Set created = Nothing
    Next
    For Each ws In copies
        RegisterRun ws
        If jump Is Nothing Then Set jump = ws.Cells(1, 1)
    Next
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    If Not created Is Nothing Then FinishTab created, code, False, False
    For Each ws In copies
        FinishTab ws, code, False, False
    Next
    Err.Raise code, , reason
End Sub
