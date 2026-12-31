Option Explicit
' Only disposable small value copies qualify. Never reconstruct a workbook from a saved snapshot.
Private lastOutput As Worksheet
Private lastImage As String

Public Sub ForgetOutput()
    Set lastOutput = Nothing
    lastImage = vbNullString
End Sub

Private Function ValueImage(ByVal ws As Worksheet) As String
    Dim cell As Range, area As Range, image As String, text As String, edge As Variant
    Set area = ws.UsedRange
    If ws.Names.Count > 0 Then Exit Function
    If area.CountLarge > 500 Or ws.Shapes.Count > 0 Or ws.ListObjects.Count > 0 Then Exit Function
    If ws.ProtectContents Or ws.Hyperlinks.Count > 0 Or ws.Comments.Count > 0 Then Exit Function
    If ws.Cells.FormatConditions.Count > 0 Or ws.CustomProperties.Count <> 6 Then Exit Function
    If ws.AutoFilterMode Or ws.PivotTables.Count > 0 Or ws.QueryTables.Count > 0 Then Exit Function
    image = ws.Name & "|" & WorkTag(ws, "Run") & "|" & area.Address & "|" & ws.Tab.ColorIndex & "|" & ws.Index
    If ws.Visible <> xlSheetVisible Or ws.ProtectDrawingObjects Or ws.ProtectScenarios Then Exit Function
    If ws.Scenarios.Count > 0 Or ws.CommentsThreaded.Count > 0 Or area.SparklineGroups.Count > 0 Then Exit Function
    image = image & "|" & ws.CodeName & "|" & ws.Tab.Color & "|" & ws.StandardWidth & "|" & ws.ScrollArea
    With ws.PageSetup
        image = image & "|" & .TopMargin & "|" & .BottomMargin & "|" & .LeftMargin & "|" & .RightMargin
        image = image & "|" & .CenterHorizontally & "|" & .CenterVertically & "|" & .PrintGridlines & "|" & .PrintHeadings
        image = image & "|" & .Orientation & "|" & .PaperSize & "|" & .Zoom & "|" & .PrintArea
        image = image & "|" & .LeftHeader & "|" & .CenterHeader & "|" & .RightHeader & "|" & .LeftFooter & "|" & .CenterFooter & "|" & .RightFooter
    End With
    For Each edge In ws.CustomProperties
        image = image & "|" & edge.Name & "/" & edge.Value
    Next
    For Each cell In area.Cells
        If cell.HasFormula Or cell.MergeCells Or IsError(cell.Value2) Then Exit Function
        If IsNull(cell.Font.Bold) Or IsNull(cell.Font.Color) Or IsNull(cell.Font.Name) Then Exit Function
        text = CStr(cell.Value2)
        If VarType(cell.Value2) = vbDouble Then text = CStr(cell.Value2) & "/" & Format$(cell.Value2, "0.0000000000000000E+00")
        image = image & "/" & cell.Font.Shadow & "/" & cell.Font.OutlineFont & "/" & cell.AddIndent & "/" & cell.Interior.PatternTintAndShade
        image = image & "|" & VarType(cell.Value2) & "/" & Len(text) & "/" & text & "/" & cell.NumberFormat & "/" & cell.Style
        image = image & "/" & cell.RowHeight & "/" & cell.ColumnWidth & "/" & cell.Interior.Color & "/" & cell.Font.Color & "/" & cell.Font.Bold & "/" & cell.Font.Italic
        image = image & "/" & cell.Font.Name & "/" & cell.Font.Size & "/" & cell.Font.Underline & "/" & cell.Font.Strikethrough
        image = image & "/" & cell.Interior.Pattern & "/" & cell.WrapText & "/" & cell.HorizontalAlignment & "/" & cell.VerticalAlignment
        image = image & "/" & cell.Locked & "/" & cell.FormulaHidden & "/" & cell.ShrinkToFit & "/" & cell.IndentLevel & "/" & cell.Orientation & "/" & cell.ReadingOrder
        image = image & "/" & cell.Interior.PatternColor & "/" & cell.Interior.TintAndShade & "/" & cell.Font.TintAndShade & "/" & cell.Font.Superscript & "/" & cell.Font.Subscript
        image = image & "/" & cell.EntireRow.Hidden & "/" & cell.EntireColumn.Hidden & "/" & cell.EntireRow.OutlineLevel & "/" & cell.EntireColumn.OutlineLevel
        For Each edge In Array(xlEdgeBottom, xlEdgeLeft, xlEdgeRight, xlEdgeTop, xlDiagonalUp, xlDiagonalDown)
            If cell.Borders(edge).LineStyle <> xlLineStyleNone Then Exit Function
        Next
    Next
    ValueImage = image
End Function

Public Sub RememberOutput(ByVal ws As Worksheet)
    ForgetOutput
    If WorkTag(ws, "Mode") <> "B13" Then Exit Sub
    On Error GoTo unavailable
    lastImage = ValueImage(ws)
    If Len(lastImage) > 0 Then Set lastOutput = ws
    Exit Sub
unavailable:
    ForgetOutput
End Sub

Private Function HasValidation(ByVal ws As Worksheet) As Boolean
    Dim hits As Range, statusCode As Long
    On Error Resume Next
    Set hits = ws.Cells.SpecialCells(xlCellTypeAllValidation)
    statusCode = Err.Number
    On Error GoTo 0
    HasValidation = Not hits Is Nothing Or (statusCode <> 0 And statusCode <> 1004)
End Function

Public Sub UndoOutput(ByVal ws As Worksheet)
    Dim member As Worksheet, nm As Name, alerts As Boolean, events As Boolean, code As Long, reason As String
    Require Not lastOutput Is Nothing, Tr("Unsafe undo")
    Require ws Is lastOutput, Tr("Unsafe undo")
    Require Application.Workbooks.Count = 1 And ws.Parent.Sheets.Count = ws.Parent.Worksheets.Count, Tr("Unsafe undo")
    Require Len(ws.Parent.Path) = 0 And Not ws.Parent.ProtectStructure, Tr("Unsafe undo")
    Require ws.Parent.Connections.Count = 0 And IsEmpty(ws.Parent.LinkSources(xlExcelLinks)), Tr("Unsafe undo")
    Require IsEmpty(ws.Parent.LinkSources(xlOLELinks)), Tr("Unsafe undo")
    Require ws.Parent.Windows.Count = 1 And ws.Parent.Windows(1).SelectedSheets.Count = 1, Tr("Unsafe undo")
    Require ws.Parent.Worksheets.Count > 1 And Not ws.Parent.HasVBProject, Tr("Unsafe undo")
    Require ValueImage(ws) = lastImage And Len(lastImage) > 0, Tr("Unsafe undo")
    For Each nm In ws.Parent.Names
        Require Left$(nm.Name, 10) = "_ETFamily_" And Not nm.Visible And Mid$(nm.RefersTo, 2) Like "#*" And Not Mid$(nm.RefersTo, 2) Like "*[!0-9]*", Tr("Unsafe undo")
    Next
    For Each member In ws.Parent.Worksheets
        Require Not HasValidation(member) And member.PivotTables.Count = 0 And member.QueryTables.Count = 0, Tr("Unsafe undo")
        Require member.Shapes.Count = 0 And member.Hyperlinks.Count = 0 And member.ListObjects.Count = 0, Tr("Unsafe undo")
        Require Not IsNull(member.UsedRange.HasFormula), Tr("Unsafe undo")
        Require member.UsedRange.HasFormula = False And member.Cells.FormatConditions.Count = 0, Tr("Unsafe undo")
    Next
    Require WorkTag(ws, "Mode") = "B13", Tr("Unsafe undo")
    If MsgBox(Tr("output.undo_confirm") & " " & ws.Name, vbYesNo Or vbDefaultButton2 Or vbExclamation) <> vbYes Then Exit Sub
    Require ws Is lastOutput And ValueImage(ws) = lastImage And Len(lastImage) > 0, Tr("Unsafe undo")
    alerts = Application.DisplayAlerts
    events = Application.EnableEvents
    On Error GoTo failed
    Application.EnableEvents = False
    Application.DisplayAlerts = False
    ws.Delete
    ForgetOutput
    Application.DisplayAlerts = alerts
    Application.EnableEvents = events
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    Application.DisplayAlerts = alerts
    Application.EnableEvents = events
    Err.Raise code, "UndoOutput", reason
End Sub


Public Function WorkTag(ByVal ws As Worksheet, ByVal key As String) As String
    Dim prop As Object
    For Each prop In ws.CustomProperties
        If prop.Name = "EngTools1" & key Then WorkTag = CStr(prop.Value)
    Next
End Function

Public Function FamilyLabel(ByVal familyRoot As String, ByVal serial As Long) As String
    Dim suffix As String, prefix As String, u As Long
    suffix = "_" & Format$(serial, "00")
    prefix = Left$(familyRoot, 31 - Len(suffix))
    u = AscW(Right$(prefix, 1)) And &HFFFF&
    If u >= &HD800& And u <= &HDBFF& Then prefix = Left$(prefix, Len(prefix) - 1)
    FamilyLabel = prefix & suffix
End Function

Public Function FamilyKey(ByVal sheetCode As String, ByVal sheetTitle As String) As String
    Dim i As Long, encoded As String
    If Len(sheetCode) > 0 Then
        FamilyKey = sheetCode
        Exit Function
    End If
    ' New workbooks may have no CodeName yet. A dot separates this namespace
    ' from VBA identifiers. Encode UTF-16 units so the hidden name is legal.
    encoded = "F."
    For i = 1 To Len(sheetTitle)
        encoded = encoded & Right$("0000" & Hex$(AscW(Mid$(sheetTitle, i, 1)) And &HFFFF&), 4)
    Next
    FamilyKey = encoded
End Function

Public Sub StartWork(ByVal anchor As Worksheet, ByRef workingSheet As Worksheet)
    Dim familyRoot As String, serial As Long, member As Worksheet, item As Object
    Dim names As New Dictionary, latest As Worksheet, candidate As String
    Dim familyID As String, counter As String, nm As Name, high As Long
    Set workingSheet = Nothing
    ForgetOutput
    familyID = WorkTag(anchor, "FamilyID")
    If Len(familyID) = 0 Then
        familyID = FamilyKey(anchor.CodeName, anchor.Name)
        ' Reuse the first registered key if Excel later assigned a CodeName.
        Dim fallback As String
        fallback = FamilyKey("", anchor.Name)
        For Each nm In anchor.Parent.Names
            If StrComp(nm.Name, "_ETFamily_" & fallback, vbTextCompare) = 0 Then familyID = fallback
        Next
    End If
    Require Len(familyID) > 0, Tr("Invalid settings") & " (family-key)"
    If Left$(familyID, 2) = "F." Then SmokeStep "family-title-key"
    counter = "_ETFamily_" & familyID
    For Each nm In anchor.Parent.Names
        If StrComp(nm.Name, counter, vbTextCompare) = 0 Then
            Require Not nm.Visible And Left$(nm.RefersTo, 1) = "=", Tr("Invalid settings") & " (counter-format)"
            Require Not Mid$(nm.RefersTo, 2) Like "*[!0-9]*", Tr("Invalid settings") & " (counter-value)"
            high = CLng(Mid$(nm.RefersTo, 2))
        End If
    Next
    familyRoot = WorkTag(anchor, "Family")
    If Len(familyRoot) = 0 Then familyRoot = anchor.Name
    Set latest = anchor
    names.CompareMode = vbTextCompare
    For Each item In anchor.Parent.Sheets
        names.Add item.Name, True
        If TypeOf item Is Worksheet Then
            Set member = item
            If StrComp(WorkTag(member, "FamilyID"), familyID, vbTextCompare) = 0 Then
                Require Len(WorkTag(member, "Run")) > 0, Tr("Invalid settings") & " (missing-run)"
                If CLng(WorkTag(member, "Number")) > serial Then
                    serial = CLng(WorkTag(member, "Number"))
                    Set latest = member
                End If
            End If
        End If
    Next
    serial = Application.Max(serial, high)
    Do
        serial = serial + 1
        candidate = FamilyLabel(familyRoot, serial)
    Loop While names.Exists(candidate)
    NextTab latest, candidate, workingSheet
    workingSheet.CustomProperties.Add "EngTools1Family", familyRoot
    workingSheet.CustomProperties.Add "EngTools1FamilyID", familyID
    workingSheet.CustomProperties.Add "EngTools1Number", CStr(serial)
    workingSheet.CustomProperties.Add "EngTools1Run", workingSheet.CodeName & "-" & serial & "-" & Format$(Now, "yyyymmddhhnnss")
End Sub

Public Sub RegisterRun(ByVal ws As Worksheet)
    Dim counter As String
    counter = "_ETFamily_" & WorkTag(ws, "FamilyID")
    ws.Parent.Names.Add Name:=counter, RefersTo:="=" & WorkTag(ws, "Number"), Visible:=False
    IndexOutput ws
End Sub

Public Function CopyInputs(ByVal area As Range, ByVal ws As Worksheet) As Range
    Dim dest As Range, col As Long, fmt As Variant
    Set dest = ws.Range(area.Address)
    dest.NumberFormat = "@"
    dest.Value2 = area.Value2
    Require dest.HasFormula = False, Tr("Invalid settings")
    For col = 1 To dest.Columns.Count
        fmt = area.Columns(col).NumberFormat
        If IsNull(fmt) Then fmt = "General"
        dest.Columns(col).NumberFormat = fmt
        dest.Columns(col).ColumnWidth = Application.Min(36, Application.Max(11, area.Columns(col).ColumnWidth))
    Next
    ws.CustomProperties.Add "EngTools1Data", dest.Address
    Set CopyInputs = dest
End Function

Public Sub FloatCharts(ByVal ws As Worksheet)
    Dim obj As ChartObject, i As Long
    For Each obj In ws.ChartObjects
        i = i + 1
        obj.Placement = xlFreeFloating
        obj.Name = "ET_" & WorkTag(ws, "Run") & "_" & i
    Next
End Sub

' Only absolute, rectangular worksheet names wholly inside the selected data
' can be rebound without adding links to the original sheet.
Public Function CleanupNames(ByVal src As Range) As Collection
    Dim nm As Name, entry As String, addr As String, token As String, owner As String
    Dim cellsNamed As Range, common As Range, namesToCopy As New Collection
    Dim printName As Boolean, cut As Long
    Require Not IsNull(src.MergeCells), "Cleanup cannot copy merged cells."
    Require Not src.MergeCells, "Cleanup cannot copy merged cells."
    Require Not IsNull(src.HasSpill), "Cleanup cannot copy spill ranges."
    Require Not src.HasSpill, "Cleanup cannot copy spill ranges."
    For Each nm In src.Parent.Names
        token = Mid$(nm.Name, InStrRev(nm.Name, "!") + 1)
        entry = nm.RefersTo
        cut = InStrRev(entry, "!")
        Require cut > 1, "Cleanup requires an absolute local range: " & token
        owner = Mid$(entry, 2, cut - 2)
        addr = Mid$(entry, cut + 1)
        Require owner = src.Parent.Name Or owner = "'" & Replace(src.Parent.Name, "'", "''") & "'", "Cleanup cannot copy a nonlocal name: " & token
        Require Left$(addr, 1) = "$" And Not addr Like "*[!A-Z0-9$:]*", "Cleanup cannot copy a dynamic or multi-area name: " & token
        Set cellsNamed = src.Parent.Range(addr)
        Require cellsNamed.Address = addr, "Cleanup requires an absolute local range: " & token
        Set common = Application.Intersect(src, cellsNamed)
        Require Not common Is Nothing, "Cleanup selection excludes a name or print area: " & token
        Require common.CountLarge = cellsNamed.CountLarge, "Cleanup selection cuts a name or print area: " & token
        printName = LCase$(token) = "print_area" Or LCase$(token) = "_xlnm.print_area"
        Require LCase$(token) <> "print_titles" And LCase$(token) <> "_xlnm.print_titles", "Cleanup cannot copy print titles."
        namesToCopy.Add Array(token, addr, nm.Visible, printName)
    Next
    Set CleanupNames = namesToCopy
End Function

Public Sub ApplyCleanupNames(ByVal dest As Worksheet, ByVal namesToCopy As Collection)
    Dim item As Variant, prefix As String, added As Name, bound As Range
    prefix = "'" & Replace(dest.Name, "'", "''") & "'!"
    For Each item In namesToCopy
        If item(3) Then
            dest.PageSetup.PrintArea = item(1)
            Require dest.PageSetup.PrintArea = item(1), "Cleanup print area was not preserved."
        Else
            Set added = dest.Names.Add(Name:=prefix & item(0), RefersTo:="=" & prefix & item(1), Visible:=item(2))
            Set bound = added.RefersToRange
            Require bound.Parent Is dest, "Cleanup name points outside its copy."
            Require bound.Address = item(1), "Cleanup name address changed."
        End If
    Next
End Sub

Public Sub ExpandMerged(ByVal src As Range, ByVal dest As Range)
    Dim cell As Range, block As Range, target As Range
    For Each cell In src.Cells
        If cell.MergeCells Then
            Set block = cell.MergeArea
            Require Application.Intersect(block, src).CountLarge = block.CountLarge, Tr("Selection crosses table boundary.")
            If cell.Address = block.Cells(1, 1).Address Then
                Set target = dest.Parent.Range(block.Address)
                target.NumberFormat = "@"
                target.Value2 = cell.Value2
                Require target.HasFormula = False, Tr("Invalid settings")
                target.NumberFormat = cell.NumberFormat
            End If
        End If
    Next
End Sub

Public Sub ExportStandalone(ByVal ws As Worksheet)
    Dim book As Workbook, dest As Worksheet, filePath As String, chartItem As ChartObject
    Dim area As Range, pic As Shape, code As Long, reason As String, oldEvents As Boolean
    Require Len(WorkTag(ws, "Run")) > 0, Tr("Choose a working sheet")
    Set area = ws.UsedRange
    Require area.CountLarge <= 3000000, Tr("Report exceeds worksheet capacity")
    filePath = FreeFileName(PickFolder(), ws.Name, ".xlsx")
    PlanExports 1, FS.GetParentFolderName(filePath)
    oldEvents = Application.EnableEvents
    On Error GoTo failed
    Application.EnableEvents = False
    ws.Calculate
    Set book = Application.Workbooks.Add(xlWBATWorksheet)
    Set dest = book.Worksheets(1)
    dest.Name = ws.Name
    Dim region As Range, col As Range
    Set region = dest.Range(area.Address)
    region.NumberFormat = "@"
    region.Value2 = area.Value2
    Require region.HasFormula = False, Tr("Invalid settings")
    region.NumberFormat = "General"
    For Each col In area.Columns
        dest.Columns(col.Column).ColumnWidth = col.ColumnWidth
        dest.Columns(col.Column).Hidden = col.EntireColumn.Hidden
    Next
    Dim part As Range, destPart As Range
    If area.CountLarge <= 100000 Then
        For Each part In area.Cells
            Set destPart = dest.Range(part.Address)
            If part.MergeCells Then
                If part.Address <> part.MergeArea.Cells(1, 1).Address Then GoTo nextPart
                dest.Range(part.MergeArea.Address).Merge
            End If
            With destPart
                .NumberFormat = part.NumberFormat
                .Font.Name = part.Font.Name
                .Font.Size = part.Font.Size
                .Font.Bold = part.Font.Bold
                .Font.Color = part.DisplayFormat.Font.Color
                .Interior.Color = part.DisplayFormat.Interior.Color
                .WrapText = part.WrapText
                .HorizontalAlignment = part.HorizontalAlignment
                .RowHeight = part.RowHeight
            End With
nextPart:
        Next
    End If
    For Each chartItem In ws.ChartObjects
        ws.Activate
        CopyOwnedChart chartItem, True
        dest.Activate
        dest.Paste
        Set pic = dest.Shapes(dest.Shapes.Count)
        pic.Left = chartItem.Left
        pic.Top = chartItem.Top
        pic.Width = chartItem.Width
        pic.Height = chartItem.Height
    Next
    Require IsEmpty(book.LinkSources(xlExcelLinks)), Tr("Invalid settings")
    Require Not FS.FileExists(filePath), Tr("Invalid settings")
    SaveGenerated book, filePath, 1, ws.ChartObjects.Count
    If Len(ValidationHome()) = 0 Then Application.StatusBar = Replace(ExportNote(0), vbCrLf, " ")
    Application.EnableEvents = oldEvents
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    On Error Resume Next
    If Not book Is Nothing Then book.Close False
    Application.EnableEvents = oldEvents
    On Error GoTo 0
    Err.Raise code, "ExportStandalone", reason
End Sub

Public Sub LoadExampleRows(ByVal sample As Dictionary, ByVal ws As Worksheet)
    Dim block As Collection, region As Range, primary As Range, key As Variant
    Dim i As Long, j As Long, col As Long, v As Variant
    col = 1
    For Each key In Array("rows", "other")
        Set block = sample(key)
        If block.Count > 0 Then
            Set region = ws.Cells(1, col).Resize(block.Count, block(1).Count)
            For i = 1 To block.Count
                For j = 1 To block(i).Count
                    v = block(i)(j)
                    If VarType(v) = vbString Then region.Cells(i, j).NumberFormat = "@"
                    If Not IsNull(v) Then region.Cells(i, j).Value2 = v
                Next
            Next
            region.Rows(1).Font.Bold = True
            region.Columns.ColumnWidth = 16
            If col = 1 Then Set primary = region
            col = col + region.Columns.Count + 2
        End If
    Next
    If sample.Exists("guide") Then
        primary.Cells(1, 1).AddComment CStr(sample("guide"))
        primary.Cells(1, 1).Comment.Shape.TextFrame.AutoSize = True
    End If
    primary.Select
End Sub

Public Sub PrepareExample(ByVal id As String, ByVal ws As Worksheet)
    If id Like "C##" Then ws.Range("B2:B5").FormulaR1C1 = "=RC[-1]*2"
    Select Case id
        Case "A01", "C05"
            ws.Range("B2").Formula = "=NA()"
            ws.Range("B3").Value2 = "#N/A text"
        Case "A10"
            ws.Range("A2:A3").Merge
        Case "A11", "C07"
            ws.Rows(3).Hidden = True
        Case "A16"
            ws.Range("B2:B4").Validation.Add xlValidateWholeNumber, xlValidAlertStop, xlBetween, 1, 10
        Case "C01"
            ws.Range("B3").Formula = "=A2*2"
        Case "C02", "C12"
            ws.Range("B3").Value2 = 0
        Case "C03"
            ws.Range("B3").ClearContents
        Case "C08"
            ws.Range("B2").Formula = "=A2*1.25"
            ws.Range("B3").Formula = "=""123"""
        Case "C10"
            ws.Range("B2").Formula = "=A2&""A1"""
    End Select
End Sub

Public Sub CreateTrainingCopy(ByVal id As String, ByVal anchor As Worksheet, ByRef dest As Worksheet)
    Dim lesson As Dictionary
    Require Not (anchor.Parent Is ThisWorkbook), Tr("Choose a data workbook.")
    Set lesson = JsonConverter.ParseJson(Asset("Training" & id))
    StartWork anchor, dest
    LoadExampleRows lesson, dest
    If lesson.Exists("volume") Then
        PrepareLarge lesson, dest
    Else
        PrepareTraining id, dest
        If id = "E02" Or id = "F10" Then dest.Cells(1, 2).Resize(lesson("height"), 1).Select
    End If
    RegisterRun dest
End Sub

Private Sub PrepareLarge(ByVal lesson As Dictionary, ByVal ws As Worksheet)
    Dim address As Variant, rowNumber As Variant
    For Each address In lesson("formulas").Keys
        ws.Range(CStr(address)).NumberFormat = "General"
        ws.Range(CStr(address)).Formula = CStr(lesson("formulas")(address))
    Next
    For Each rowNumber In lesson("hidden_rows")
        ws.Rows(CLng(rowNumber)).Hidden = True
    Next
End Sub

Private Sub PrepareTraining(ByVal id As String, ByVal ws As Worksheet)
    Dim r As Long
    With ws
        Select Case id
            Case "A01"
                .Range("B2").Formula = "=NA()"
                .Range("B10").Formula = "=1/0"
            Case "A10"
                For r = 2 To 30 Step 4
                    .Cells(r, 1).Resize(4, 1).Merge
                Next
            Case "A11"
                .Range("A3,A7,A13").EntireRow.Hidden = True
            Case "A16"
                .Range("B2:B33").Validation.Add xlValidateWholeNumber, xlValidAlertStop, xlBetween, 1, 10
            Case "C01" To "C05", "C07" To "C12"
                .Range("B2:B33").NumberFormat = "General"
                .Range("B2:B33").FormulaR1C1 = "=RC[-1]*2"
                Select Case id
                    Case "C01": .Range("B12").Formula = "=A11*2"
                    Case "C02", "C12": .Range("B12").Value2 = 0
                    Case "C03": .Range("B12").ClearContents
                    Case "C05"
                        .Range("B5").Formula = "=NA()"
                        .Range("B9").Formula = "=1/0"
                        .Range("B15").Formula = "=VALUE(""NG"")"
                    Case "C07": .Range("A3,A11,A17").EntireRow.Hidden = True
                    Case "C08"
                        .Range("B12").Formula = "=A12*1.25"
                        .Range("B13").Formula = "=""123"""
                    Case "C10": .Range("B12").Formula = "=A12&""A1"""
                End Select
        End Select
        If id = "A01" Or id = "C05" Then .Range("B3").Value2 = "#N/A text"
    End With
End Sub

' Retry only CLIPBRD_E_CANT_OPEN. Never retry a paste or a workbook operation.
Public Sub CopyOwnedChart(ByVal item As ChartObject, ByVal asPicture As Boolean)
    Dim attempt As Long, code As Long, reason As String
    For attempt = 1 To 4
        Err.Clear
        On Error Resume Next
        If asPicture Then
            item.Chart.CopyPicture xlScreen, xlPicture
        Else
            item.Copy
        End If
        code = Err.Number
        reason = Err.Description
        On Error GoTo 0
        If code = 0 Then Exit Sub
        If code <> &H800401D0 Or attempt = 4 Then Err.Raise code, "CopyOwnedChart", reason
        Application.Wait Now + TimeSerial(0, 0, 1)
    Next
End Sub
