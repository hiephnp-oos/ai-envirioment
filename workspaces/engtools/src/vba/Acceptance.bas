Option Explicit
Private tracePath As String
Private testingAnalysis As Boolean
Public Sub BeginCapTrace()
    Dim path As String
    On Error GoTo unavailable
    path = Home("Logs") & "Capability-" & RunID & ".steps"
    WriteText path, "begin-capability-v2" & vbLf
    tracePath = path
    Exit Sub
unavailable:
    tracePath = vbNullString
End Sub
Public Sub EndCapTrace(ByVal code As Long)
    If code = 0 Then
        SmokeStep "complete"
    Else
        SmokeStep "exit-" & CStr(code)
    End If
    tracePath = vbNullString
End Sub
Public Function InAnalysisSmoke() As Boolean
    InAnalysisSmoke = testingAnalysis
End Function
Public Sub SmokeStep(ByVal stepCode As String)
    If Len(tracePath) = 0 Then Exit Sub
    ' Diagnostic writes must never replace a report error.
    On Error GoTo unavailable
    WriteText tracePath, stepCode & vbLf, False, True
    Exit Sub
unavailable:
    tracePath = vbNullString
End Sub
' Called only from the owned Windows build instance.
Public Function InspectionSmoke(ByVal sourceName As String, ByVal destination As String) As String
    Dim area As Range, report As Workbook, req As New Dictionary, options As New Dictionary
    Dim answerData As Dictionary, code As Long, reason As String, origin As String
    On Error GoTo failed
    tracePath = vbNullString
    If FS.GetParentFolderName(destination) = ThisWorkbook.Path Then
        Select Case FS.GetFileName(destination)
            Case "dot.xlsx", "comma.xlsx"
                Dim traceFile As String
                traceFile = Left$(destination, Len(destination) - 5) & ".steps"
                If FS.FileExists(traceFile) Then tracePath = traceFile
        End Select
    End If
    SmokeStep "start-engine"
    StartEngine
    SmokeStep "select-sample"
    Set area = Application.Workbooks(sourceName).Worksheets(1).Range("A1:H6")
    req.Add "op", "run"
    req.Add "mode", "inspect"
    req.Add "options", options
    SmokeStep "capture-range"
    req.Add "a", Capture(area, False, "Measurement")
    SmokeStep "calculate"
    Set answerData = Answer(req)
    SmokeStep "create-report"
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    SmokeStep "render"
    Render answerData, report, "", standaloneXlsx:=True
    Require Not FS.FileExists(destination), Tr("Output file already exists")
    SmokeStep "save-xlsx"
    SaveGenerated report, destination, 1
    SmokeStep "saved"
    InspectionSmoke = "OK"
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    reason = Err.Description
cleanup:
    On Error Resume Next
    SmokeStep "close-report"
    If Not report Is Nothing Then report.Close False
    SmokeStep "release-engine"
    StopEngine
    tracePath = vbNullString
    On Error GoTo 0
    If code <> 0 Then InspectionSmoke = origin & " " & CStr(code) & " " & reason
End Function

Public Sub SmokeExpect(ByRef issues As String, ByVal checkName As String, ByVal wanted As Variant, ByVal observed As Variant)
    If IsNull(observed) Then
        issues = issues & vbLf & checkName & " expected=[" & CStr(wanted) & "] actual=<Null>"
    ElseIf observed <> wanted Then
        issues = issues & vbLf & checkName & " expected=[" & CStr(wanted) & "] actual=[" & CStr(observed) & "]"
    End If
End Sub

Private Sub SmokeLabel(ByRef issues As String, ByRef snapshot As String, ByVal host As Object, ByVal key As String, ByVal captionText As String, ByVal strong As Boolean)
    Dim part As Object, box As Object, checkName As String, weight As Boolean
    On Error GoTo failed
    checkName = key
    For Each part In host.Controls
        If part.Name = key Then
            Set box = part
            Exit For
        End If
    Next
    If box Is Nothing Then
        SmokeExpect issues, key, "present", "missing"
        snapshot = snapshot & " " & key & "=missing"
        Exit Sub
    End If
    checkName = key & ".Caption"
    SmokeExpect issues, checkName, captionText, box.Caption
    checkName = key & ".Font.Bold"
    weight = CBool(box.Font.Bold)
    snapshot = snapshot & " " & checkName & "=" & CStr(weight)
    SmokeExpect issues, checkName, strong, weight
    If weight <> strong Then
        issues = issues & " (" & box.Font.Name & ", " & box.Font.Size & " pt, Weight=" & box.Font.Weight & ")"
    End If
    Exit Sub
failed:
    issues = issues & vbLf & checkName & " expected=[" & IIf(checkName = key, "present", IIf(checkName = key & ".Caption", captionText, CStr(strong))) & "] actual=error " & Err.Number & " " & Err.Description
End Sub

Private Sub SmokeHelp(ByVal finder As ToolFinder, ByVal idx As Long, ByRef issues As String, ByRef snapshot As String)
    Dim labels As Dictionary, registry As Dictionary, guide As Dictionary, quick As Dictionary
    Dim locale As String, lang As String, stepName As String
    On Error GoTo failed
    lang = IIf(idx = 0, "VN", "ZH")
    locale = IIf(idx = 0, "vi", "zh-Hans")
    stepName = "A13 assets"
    Set labels = ExplorerLabels(idx + 1)
    Set registry = JsonConverter.ParseJson(Asset("Catalog"))
    Set guide = JsonConverter.ParseJson(Asset("HelpA13"))
    Set quick = guide("quickUse")
    stepName = "A13 render"
    finder.SearchBox.Value = "A13"
    ' Read the final controls only after both panes have finished layout.
    snapshot = "A13 SelectedID=" & finder.SelectedID & " LanguageBox.Value=" & finder.LanguageBox.Value
    SmokeExpect issues, "SelectedID", "A13", finder.SelectedID
    SmokeExpect issues, "LanguageBox.Value", lang, finder.LanguageBox.Value
    SmokeLabel issues, snapshot, finder.Details, "QuickEN", quick("en"), False
    SmokeLabel issues, snapshot, finder.Details, "QuickENLocal", quick(locale), False
    SmokeLabel issues, snapshot, finder.Details, "TitleEN", registry("A13")("Title")(1), True
    SmokeLabel issues, snapshot, finder.DemoPane, "BeforePanel", labels("PreviewInput"), True
    SmokeLabel issues, snapshot, finder.Details, "PurposeEN", guide("purpose")("en"), False
    SmokeLabel issues, snapshot, finder.Details, "PurposeENLocal", guide("purpose")(locale), False
    SmokeLabel issues, snapshot, finder.Details, "InputEN", guide("input")("en"), False
    SmokeLabel issues, snapshot, finder.Details, "InputENLocal", guide("input")(locale), False
    SmokeLabel issues, snapshot, finder.Details, "OutputEN", guide("output")("en"), False
    SmokeLabel issues, snapshot, finder.Details, "OutputENLocal", guide("output")(locale), False
    stepName = "A13 preview"
    SmokeExpect issues, "PreviewContains(0.75)", True, finder.PreviewContains("0.75")
    Exit Sub
failed:
    issues = issues & vbLf & stepName & " expected=success actual=error " & Err.Number & " " & Err.Description
End Sub

Private Sub SmokeFinder(ByVal idx As Long, ByRef failures As String, ByRef readings As String)
    Dim finder As ToolFinder, issues As String, stepName As String, lastCaption As String, snapshot As String
    On Error GoTo failed
    stepName = "ToolFinder.Setup"
    Set finder = New ToolFinder
    ' CheckViewport toggles once with testLayout set. Setup suppresses Change while loading.
    finder.Setup "findTools", "", 1 - idx
    SmokeExpect issues, "Tool catalog", 163, finder.ResultCount
    SmokeExpect issues, "LanguageBox.ListCount", 2, finder.LanguageBox.ListCount
    SmokeExpect issues, "LocalName0.Visible", True, finder.LocalName0.Visible
    SmokeExpect issues, "Explorer translations", True, InStr(finder.Confirm.Caption, " / ") > 0
    SmokeExpect issues, "Details.Count > 8", True, finder.Details.Controls.Count > 8
    SmokeExpect issues, "DemoPane.Count > 2", True, finder.DemoPane.Controls.Count > 2
    SmokeExpect issues, "SearchBox.Visible", True, finder.SearchBox.Visible
    SmokeExpect issues, "SearchTitle.Visible", True, finder.SearchTitle.Visible
    SmokeExpect issues, "Help within width", True, finder.Details.Left + finder.Details.Width <= finder.InsideWidth
    SmokeExpect issues, "Confirm within height", True, finder.Confirm.Top + finder.Confirm.Height <= finder.InsideHeight
    stepName = "Unicode search"
    finder.SearchBox.Value = ChrW(&H4E2D) & ChrW(&H1EC7)
    SmokeExpect issues, stepName, ChrW(&H4E2D) & ChrW(&H1EC7), finder.SearchBox.Value
    finder.SearchBox.Value = ""
    stepName = "CheckViewport"
    finder.CheckViewport issues
    stepName = "Last tool"
    finder.ResultsBar.Value = 163 - finder.PageSize
    SmokeExpect issues, "ResultsBar.Value", 163 - finder.PageSize, finder.ResultsBar.Value
    lastCaption = finder.Controls("English" & (finder.PageSize - 1)).Caption
    SmokeExpect issues, "Last caption nonempty", True, Len(lastCaption) > 0
    SmokeExpect issues, "Last caption I20 position", 0, InStr(lastCaption, "I20")
    stepName = "SPC group"
    finder.ScopeBox.ListIndex = 7
    SmokeExpect issues, "SPC count", 23, finder.ResultCount
    SmokeExpect issues, "SPC group", "E", Left$(finder.SelectedID, 1)
    finder.ScopeBox.ListIndex = 0
    stepName = "Dashboard search"
    finder.SearchBox.Value = "H09"
    SmokeExpect issues, "Dashboard matches >= 1", True, finder.ResultCount >= 1
    SmokeExpect issues, "Dashboard selection", "H09", finder.SelectedID
    SmokeHelp finder, idx, issues, snapshot
    stepName = "Empty results"
    finder.SearchBox.Value = "ZZZZZZZZZZZZZZZZ"
    SmokeExpect issues, "Empty count", 0, finder.ResultCount
    SmokeExpect issues, "Empty ResultsBar.Enabled", False, finder.ResultsBar.Enabled
    SmokeExpect issues, "Empty PinButton.Enabled", False, finder.PinButton.Enabled
    SmokeExpect issues, "Empty Confirm.Enabled", False, finder.Confirm.Enabled
    SmokeExpect issues, "Empty ExampleButton.Enabled", False, finder.ExampleButton.Enabled
    SmokeExpect issues, "Empty DemoPane.Count", 0, finder.DemoPane.Controls.Count
    GoTo cleanup
failed:
    issues = issues & vbLf & stepName & " expected=success actual=error " & Err.Number & " " & Err.Description
cleanup:
    readings = readings & vbLf & IIf(idx = 0, "VN ", "ZH ") & snapshot
    If Len(issues) Then failures = failures & vbLf & "Help " & IIf(idx = 0, "VN", "ZH") & issues
    If Not finder Is Nothing Then Unload finder
End Sub

' Owned build process only. No user presets or modal UI.
Public Function FormSmoke() As String
    Dim panel As SettingsForm, editor As RunForm, q As New Dictionary
    Dim data As Dictionary, checkData As Dictionary, k As Variant
    On Error GoTo failed
    Dim failures As String, readings As String
    StartEngine
    q.Add "op", "config"
    q.Add "nativeForm", True
    q.Add "mode", "settings"
    Set data = Answer(q)
    Set panel = New SettingsForm
    Load panel
    panel.Populate data("options")
    q.Add "edit", panel.EditText()
    Set checkData = Answer(q)
    SmokeExpect failures, "Settings count", 15, checkData("options").Count
    For Each k In data("options").Keys
        SmokeExpect failures, "Settings " & k, data("options")(k), checkData("options")(k)
    Next
    q.Remove "edit"
    q("mode") = "capability"
    Set data = Answer(q)
    Set editor = New RunForm
    Load editor
    PrepareEditor editor, CStr(data("edit"))
    SmokeExpect failures, "OptionsBox.MultiLine", True, editor.OptionsBox.MultiLine
    SmokeExpect failures, "OptionsBox line breaks", True, InStr(CStr(editor.OptionsBox.Value), vbLf) > 0
    q.Add "edit", CStr(editor.OptionsBox.Value)
    Set checkData = Answer(q)
    SmokeExpect failures, "Configuration round trip", data("edit"), checkData("edit")
    SmokeFinder 0, failures, readings
    SmokeFinder 1, failures, readings
    If Len(failures) Then
        FormSmoke = "FAIL" & failures & readings
    Else
        FormSmoke = "OK"
    End If
    GoTo cleanup
failed:
    FormSmoke = "expected=success actual=error " & CStr(Err.Number) & " " & Err.Description & failures & readings
cleanup:
    On Error Resume Next
    If Not panel Is Nothing Then Unload panel
    If Not editor Is Nothing Then Unload editor
    StopEngine
    On Error GoTo 0
End Function

Public Function CheckedMetric(ByVal cell As Range, ByVal phase As String) As Double
    Dim v As Variant
    SmokeStep phase & "-" & cell.Address(False, False) & "-sheet-" & cell.Parent.Index
    v = cell.Value2
    SmokeStep phase & "-type-" & VarType(v) & "-" & TypeName(v) & "-array-" & CStr(cell.HasArray)
    SmokeStep phase & "-calc-" & Application.CalculationState & "-grid-" & gridStatus
    Select Case VarType(v)
    Case vbDouble, vbSingle, vbCurrency, vbByte, vbInteger, vbLong
        CheckedMetric = CDbl(v)
    Case Else
        Err.Raise 13, "CheckedMetric", phase & " " & cell.Address & " " & TypeName(v)
    End Select
End Function

Private Sub CheckLinkedEdit(ByVal anchor As Worksheet, ByVal kind As String, ByVal mode As String, ByVal address As String, ByVal change As String, ByVal metric As String)
    Dim demo As Worksheet, tabOut As Worksheet, area As Range, captured As Dictionary
    Dim config As New Dictionary, chosen As Dictionary, req As New Dictionary, result As Dictionary
    Dim oldValue As Double, countBefore As Long
    SmokeStep "linked-" & mode
    MakeSample anchor, kind, 121
    Set demo = anchor.Parent.ActiveSheet
    Set area = demo.Range(address)
    Set captured = ChartSelection(area, False, mode)
    config.Add "op", "config"
    config.Add "nativeForm", True
    config.Add "mode", mode
    config.Add "selection", captured
    config.Add "headers", captured("keys")
    Set chosen = Answer(config)
    req.Add "op", "run"
    req.Add "mode", mode
    req.Add "a", captured
    req.Add "options", chosen("options")
    req.Add "quick", True
    req.Add "linked", True
    Set result = Answer(req)
    countBefore = anchor.Parent.Sheets.Count
    NextTab demo, "ET " & mode, tabOut
    SmokeStep "render-" & mode
    RenderQuick result, tabOut, mode, area, req
    SmokeStep "check-placement-" & mode
    If anchor.Parent.Sheets.Count <> countBefore + 1 Or tabOut.ChartObjects.Count = 0 Then Err.Raise 5, , mode & " chart placement"
    Dim beforeEdit As Double, afterEdit As Double, points As Variant
    SmokeStep "initial-calc"
    tabOut.Calculate
    oldValue = CheckedMetric(tabOut.Range(metric), "initial")
    beforeEdit = CheckedMetric(demo.Range(change), "source")
    SmokeStep "write-edit"
    demo.Range(change).Value2 = beforeEdit + 50
    SmokeStep "dependent-calc"
    tabOut.Calculate
    afterEdit = CheckedMetric(tabOut.Range(metric), "edited")
    If Abs(afterEdit - oldValue) < 0.000001 Then Err.Raise 5, , mode & " stale result"
    If mode = "dashboard" Then
        Require CheckedMetric(tabOut.Range("C2"), "count") = 100, "Dashboard count"
        Require Abs(afterEdit - oldValue - 0.5) < 0.000000001, "Dashboard mean delta"
        points = tabOut.ChartObjects(1).Chart.SeriesCollection(1).Values
        Require Abs(points(LBound(points)) - beforeEdit - 50) < 0.000000001, "Dashboard first point"
    End If
    SmokeStep "verified-" & mode
End Sub

Private Sub CheckWorkFamily()
    Dim wb As Workbook, original As Worksheet, firstCopy As Worksheet, ws As Worksheet, data As Range
    Dim i As Long, code As Long, reason As String, req As New Dictionary, pick As New Dictionary, cfg As Dictionary, answerData As Dictionary
    On Error GoTo failed
    Set wb = Application.Workbooks.Add(xlWBATWorksheet)
    Set original = wb.Worksheets(1)
    original.Name = "A"
    original.Range("A1").Value2 = "Sequence"
    original.Range("B1").Value2 = "Measurement"
    For i = 1 To 100
        original.Cells(i + 1, 1).Value2 = i
        original.Cells(i + 1, 2).Value2 = i
    Next
    StartWork original, firstCopy
    Set data = CopyInputs(original.Range("A1:B101"), firstCopy)
    pick.Add "op", "config"
    pick.Add "mode", "dashboard"
    pick.Add "nativeForm", True
    pick.Add "selection", ChartSelection(data, False, "dashboard")
    pick.Add "headers", pick("selection")("keys")
    Set cfg = Answer(pick)
    req.Add "op", "run"
    req.Add "mode", "dashboard"
    req.Add "options", cfg("options")
    req.Add "a", pick("selection")
    req.Add "quick", True
    req.Add "linked", True
    Set answerData = Answer(req)
    RenderQuick answerData, firstCopy, "dashboard", data, req, 5
    FloatCharts firstCopy
    RegisterRun firstCopy
    Require firstCopy.Name = "A_01" And wb.Sheets.Count = 2, "First copy"
    Require firstCopy.ChartObjects.Count >= 2, "Working charts"
    Require Abs(CheckedMetric(firstCopy.Range("H2"), "work") - 50.5) < 0.000000001, "Initial mean"
    firstCopy.Range("B2").Value2 = 51
    firstCopy.Calculate
    Require Abs(CheckedMetric(firstCopy.Range("H2"), "work") - 51) < 0.000000001, "Local mean"
    Require original.Range("B2").Value2 = 1, "Source edited"
    original.Range("B2").Value2 = 20
    firstCopy.Calculate
    Require Abs(CheckedMetric(firstCopy.Range("H2"), "isolated") - 51) < 0.000000001, "Source leaked"
    original.Range("B2").Value2 = 1
    StartWork original, ws
    RegisterRun ws
    Require ws.Name = "A_02", "Second copy"
    StartWork firstCopy, ws
    Set data = CopyInputs(firstCopy.Range("A1:B101"), ws)
    Require ws.Name = "A_03" And data.Cells(2, 2).Value2 = 51, "Copy lineage"
    For i = 4 To 10
        StartWork original, ws
    Next
    Require ws.Name = "A_10", "Two digits"
    Require FamilyLabel("A", 100) = "A_100", "Three digits"
    ws.Name = "Lot_01"
    Dim unrelated As Worksheet
    Set unrelated = wb.Worksheets.Add(After:=ws)
    unrelated.Name = "Batch_01"
    StartWork unrelated, ws
    Require ws.Name = "Batch_01_01", "Unrelated suffix"
    original.Range("C2").Formula = "=B2+1"
    Dim graph As Dictionary
    Set graph = LocalReferences(original.Range("A1:C2"), "trace")
    Require graph("edges").Count = 1 And graph("formulas")(1)(3) = "=B2+1", "Local dependency"
    Set graph = LocalReferences(original.Range("C1:C2"), "keep")
    Require graph("unresolved").Count = 1 And graph("formulas").Count = 0, "External precedent"
    original.Range("C2").ClearContents
    wb.Close False
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    If Not wb Is Nothing Then wb.Close False
    Err.Raise code, "CheckWorkFamily", reason
End Sub

Public Function AnalysisSmoke(Optional ByVal suffix As String = "") As String
    Dim oldEvents As Boolean, oldScreen As Boolean, testPath As String
    oldEvents = Application.EnableEvents
    oldScreen = Application.ScreenUpdating
    Dim inputBook As Workbook, report As Workbook, sample As Variant
    Dim matrix(1 To 31, 1 To 2) As Variant, i As Long, data As Dictionary
    Dim req As New Dictionary, opts As New Dictionary, stepName As String
    On Error GoTo failed
    If suffix = "dot" Or suffix = "comma" Then
        testPath = ThisWorkbook.Path & "\analysis-" & suffix & ".steps"
        If FS.FileExists(testPath) Then tracePath = testPath
    End If
    testingAnalysis = True
    SmokeStep "analysis-start"
    stepName = "start"
    StartEngine
    sample = Array(100, 101, 99, 100, 102, 100, 99, 101, 100, 98, 101, 100, 99, 100, 101, 102, 99, 100, 101, 100, 98, 100, 101, 99, 100, 101, 100, 99, 100, 110)
    matrix(1, 1) = "Sequence"
    matrix(1, 2) = "Measurement"
    For i = 1 To 30
        matrix(i + 1, 1) = i
        matrix(i + 1, 2) = sample(i - 1)
    Next
    stepName = "capture"
    Set inputBook = Application.Workbooks.Add(xlWBATWorksheet)
    inputBook.Worksheets(1).Range("A1:B31").Value2 = matrix
    opts.Add "order", "Sequence"
    req.Add "mode", "spc"
    req.Add "op", "run"
    req.Add "options", opts
    req.Add "a", Capture(inputBook.Worksheets(1).Range("A1:B31"), False, "Measurement")
    stepName = "picker"
    Dim picker As PickerForm, pickerReq As New Dictionary, chosen As Dictionary
    pickerReq.Add "op", "config"
    pickerReq.Add "nativeForm", True
    pickerReq.Add "mode", "spc"
    pickerReq.Add "headers", req("a")("keys")
    pickerReq.Add "selection", req("a")
    Set chosen = Answer(pickerReq)
    If Not chosen("direct") Then Err.Raise 5, , "Automatic SPC detection"
    pickerReq.Remove "selection"
    Set picker = New PickerForm
    Load picker
    picker.Setup pickerReq, chosen, inputBook.Worksheets(1).Range("A1:B31")
    Set chosen = picker.Resolve()
    If chosen("options")("order") <> "Sequence" Then Err.Raise 5, , "Picker order"
    req.Remove "options"
    req.Add "options", chosen("options")
    stepName = "calculate"
    Set data = Answer(req)
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    stepName = "render"
    Render data, report, ""
    stepName = "verify"
    With report.Worksheets("Control")
        If report.Worksheets("Charts").ChartObjects.Count <> 2 Then Err.Raise 5, , "Control chart count"
        If CStr(.Range("J31").Value2) <> "1" Then Err.Raise 5, , "Rule 1 at sample 30"
    End With
    If report.Worksheets("Dashboard").ChartObjects.Count <> 1 Then Err.Raise 5, , "Dashboard chart count"
    SmokeStep "capability-wide"
    stepName = "automatic capability"
    report.Close False
    Set report = Nothing
    Dim specs(1 To 31, 1 To 3) As Variant
    specs(1, 1) = "LSL"
    specs(1, 2) = "USL"
    specs(1, 3) = "Target"
    For i = 2 To 31
        specs(i, 1) = 50
        specs(i, 2) = 150
        specs(i, 3) = 100
    Next
    inputBook.Worksheets(1).Range("C1:E31").Value2 = specs
    Set pickerReq = New Dictionary
    pickerReq.Add "op", "config"
    pickerReq.Add "mode", "capability"
    pickerReq.Add "nativeForm", True
    pickerReq.Add "selection", ChartSelection(inputBook.Worksheets(1).Range("A1:E31"), False, "capability")
    pickerReq.Add "headers", pickerReq("selection")("keys")
    Set chosen = Answer(pickerReq)
    If Not chosen("direct") Then Err.Raise 5, , "Automatic capability detection"
    Set req = New Dictionary
    req.Add "op", "run"
    req.Add "mode", "capability"
    req.Add "options", chosen("options")
    req.Add "a", pickerReq("selection")
    Set data = Answer(req)
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    stepName = "capability layout"
    Render data, report, ""
    If report.Worksheets("Charts").ChartObjects.Count <> 2 Then Err.Raise 5, , "Capability and scale chart count"
    If VarType(report.Worksheets("Charts").Range("A3").Value2) <> vbDouble Then Err.Raise 5, , "Numeric Cpk"
    If report.Worksheets("Charts").ChartObjects(1).Chart.SeriesCollection(1).ChartType <> xlColumnClustered Then Err.Raise 5, , "Histogram columns"
    If report.Worksheets("Diagnostics").ChartObjects.Count <> 4 Then Err.Raise 5, , "Diagnostics count"
    If CStr(report.Worksheets("Charts").Range("A2").Value2) <> "Cpk" Then Err.Raise 5, , "Missing Cpk"
    report.Close False
    Set report = Nothing
    stepName = "capability sample"
    SmokeStep "capability-sample"
    inputBook.Activate
    Require FamilyKey("", "A") = "F.0041", "Missing CodeName"
    Require FamilyKey("", "A B") = "F.004100200042", "Encoded title"
    Require FamilyKey("Sheet1", "A") = "Sheet1", "Existing CodeName"
    If Len(inputBook.Worksheets(1).CodeName) = 0 Then SmokeStep "sample-empty-code"
    MakeSample inputBook.Worksheets(1), "capability", 121
    stepName = "capability sample selection"
    Dim sampleSheet As Worksheet, checkedSheet As Worksheet
    Set sampleSheet = inputBook.Worksheets(2)
    Require Len(WorkTag(sampleSheet, "FamilyID")) > 0, "Empty sample family"
    Require Len(WorkTag(sampleSheet, "Run")) > 0, "Missing sample run"
    Require sampleSheet.Name = FamilyLabel(inputBook.Worksheets(1).Name, 1), "Sample copy name"
    sampleSheet.Range("C2:C126").Value2 = 99
    sampleSheet.Range("D2:D126").Value2 = 101
    pickerReq.Remove "selection"
    pickerReq.Add "selection", ChartSelection(sampleSheet.Range("A1:E126"), False, "capability")
    Set chosen = Answer(pickerReq)
    If Not chosen("direct") Then Err.Raise 5, , "Sample detection"
    req.Remove "options"
    req.Add "options", chosen("options")
    req.Remove "a"
    req.Add "a", pickerReq("selection")
    req.Add "tablesOnly", True
    stepName = "capability sample calculation"
    Set data = Answer(req)
    If data("pages").Count <> 0 Then Err.Raise 5, , "Unexpected page"
    Application.EnableEvents = False
    Application.ScreenUpdating = False
    stepName = "capability tables"
    SmokeStep "capability-tables"
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    Render data, report, "", True
    For Each checkedSheet In report.Worksheets
        If checkedSheet.ChartObjects.Count <> 0 Then Err.Raise 5, , "Unexpected chart"
    Next
    With report.Worksheets("Capability")
        If Abs(.Range("F2").Value2 - 0.2733471735) > 0.000001 Then Err.Raise 5, , "Sample Cpk"
        If Abs(.Range("J2").Value2 - 0.2730793084) > 0.000001 Then Err.Raise 5, , "Sample Ppk"
    End With
    report.Close False
    Set report = Nothing
    stepName = "capability six series"
    SmokeStep "capability-six-series"
    req.Remove "tablesOnly"
    Set data = Answer(req)
    Set report = Application.Workbooks.Add(xlWBATWorksheet)
    Render data, report, ""
    If report.Worksheets("Charts").ChartObjects(1).Chart.SeriesCollection.Count <> 6 Then Err.Raise 5, , "Missing fit series"
    If report.Worksheets("Diagnostics").ChartObjects.Count <> 4 Then Err.Raise 5, , "Sample diagnostics"
    stepName = "quick capability"
    Dim compactTab As Worksheet, priorCount As Long
    priorCount = inputBook.Sheets.Count
    req.Add "quick", True
    req.Add "linked", True
    Set data = Answer(req)
    NextTab sampleSheet, "ET capability", compactTab
    RenderQuick data, compactTab, "capability", sampleSheet.Range("A1:E126"), req
    If inputBook.Sheets.Count <> priorCount + 1 Or compactTab.Index <> sampleSheet.Index + 1 Then Err.Raise 5, , "Unexpected output sheet"
    If compactTab.ChartObjects.Count <> 1 Or Not compactTab.Columns(14).Hidden Then Err.Raise 5, , "Quick histogram layout"
    If compactTab.ChartObjects(1).Chart.PlotVisibleOnly Then Err.Raise 5, , "Hidden series"
    If Abs(compactTab.Range("A3").Value2 - 0.2733471735) > 0.000001 Or sampleSheet.Range("C2").Value2 <> 99 Then Err.Raise 5, , "Quick sample mismatch"
    stepName = "linked capability"
    SmokeStep "linked-capability"
    If Not compactTab.Range("B37").HasFormula Or Not compactTab.Range("N2").HasArray Then Err.Raise 5, , "Expected linked formulas"
    Dim oldReading As Double, oldMean As Double
    oldReading = sampleSheet.Range("B2").Value2
    oldMean = compactTab.Range("K10").Value2
    sampleSheet.Range("B2").Value2 = oldReading + 5
    compactTab.Calculate
    If Abs(compactTab.Range("K10").Value2 - oldMean - 0.04) > 0.000001 Then Err.Raise 5, , "Source link"
    compactTab.Range("B37").Value2 = oldReading
    compactTab.Calculate
    If Abs(compactTab.Range("K10").Value2 - oldMean) > 0.000001 Or sampleSheet.Range("B2").Value2 <> oldReading + 5 Then Err.Raise 5, , "Local override"
    Application.ScreenUpdating = oldScreen
    Application.EnableEvents = oldEvents
    SmokeStep "live-xbar"
    stepName = "live Xbar-R"
    inputBook.Activate
    Dim demo As Worksheet, linked As Worksheet, previousLimit As Double, previousMean As Double
    MakeSample inputBook.Worksheets(1), "xr", 121
    Set demo = inputBook.ActiveSheet
    BuildLive demo.Range("A1:E31"), 0, 5, True, True
    Set linked = inputBook.ActiveSheet
    If linked.ChartObjects.Count <> 2 Then Err.Raise 5, , "Live SPC chart count"
    previousLimit = linked.Range("E38").Value2
    previousMean = linked.Range("B38").Value2
    linked.Range("D3").Value2 = 2
    linked.Calculate
    If linked.Range("E38").Value2 >= previousLimit Then Err.Raise 5, , "Live SPC sigma edit"
    linked.Range("N5").Value2 = linked.Range("N5").Value2 + 5
    linked.Calculate
    If Abs(linked.Range("B38").Value2 - previousMean - 1) > 0.000001 Then Err.Raise 5, , "Live SPC data edit"
    If Abs(linked.Range("N5").Value2 - demo.Range("A2").Value2 - 5) > 0.000001 Then Err.Raise 5, , "Source data changed"
    demo.Range("B2").Value2 = demo.Range("B2").Value2 + 5
    linked.Calculate
    If Abs(linked.Range("B38").Value2 - previousMean - 2) > 0.000001 Then Err.Raise 5, , "Live SPC source link"
    stepName = "linked dashboard"
    CheckLinkedEdit inputBook.Worksheets(1), "imr", "dashboard", "A1:B101", "B2", "D2"
    stepName = "linked pareto"
    CheckLinkedEdit inputBook.Worksheets(1), "pareto", "pareto", "A1:B7", "B2", "O2"
    stepName = "linked gage"
    CheckLinkedEdit inputBook.Worksheets(1), "gage", "gage", "A1:D91", "D2", "E6"
    stepName = "working family"
    SmokeStep "working-family"
    Application.EnableEvents = False
    CheckWorkFamily
    AnalysisSmoke = "OK"
    GoTo cleanup
failed:
    AnalysisSmoke = stepName & " " & CStr(Err.Number) & " " & Err.Source & " line " & Erl & " " & Err.Description
cleanup:
    testingAnalysis = False
    On Error Resume Next
    If Not report Is Nothing Then report.Close False
    If Not picker Is Nothing Then Unload picker
    If Not inputBook Is Nothing Then inputBook.Close False
    Application.ScreenUpdating = oldScreen
    Application.EnableEvents = oldEvents
    StopEngine
    tracePath = vbNullString
    On Error GoTo 0
End Function

' Exercise the live group filter and actual user form without writing preferences.
Private Function BoundsSeparator() As String
    BoundsSeparator = vbLf & "---" & vbLf
End Function

Public Function ValidationBounds(ByVal id As String) As String
    Dim f As ToolFinder, i As Long
    Require id Like "[A-I]##", "Tool ID"
    For i = 0 To 1
        Set f = New ToolFinder
        f.Setup "group" & Left$(id, 1), id, i
        ValidationBounds = ValidationBounds & f.BoundsRecord & BoundsSeparator()
        f.CheckCompact
        ValidationBounds = ValidationBounds & "compact|" & f.BoundsRecord & BoundsSeparator()
        Unload f
        Set f = Nothing
    Next
End Function

Public Function ValidationRoute(ByVal id As String) As String
    Dim chooser As ToolFinder, registry As Dictionary, reason As String
    On Error GoTo failed
    Require id Like "[A-I]##", "Invalid tool ID"
    Set registry = JsonConverter.ParseJson(Asset("Catalog"))
    Dim lesson As Dictionary, languageKey As String, secondaryIndex As Long
    Set lesson = JsonConverter.ParseJson(Asset("Help" & id))
    For secondaryIndex = 0 To 1
        languageKey = IIf(secondaryIndex = 1, "zh-Hans", "vi")
        Set chooser = New ToolFinder
        chooser.Setup "group" & Left$(id, 1), id, secondaryIndex
        Require chooser.LanguageBox.ListIndex = secondaryIndex, "Help language"
        Require chooser.SelectedID = id And chooser.Confirm.Enabled, "Finder mapping"
        With chooser.Details.Controls
            Require .Item("TitleEN").Caption = registry(id)("Title")(1), "Help title"
            Require .Item("PurposeEN").Caption = lesson("purpose")("en"), "Help purpose"
            Require .Item("PurposeENLocal").Caption = lesson("purpose")(languageKey), "Localized purpose"
            Require .Item("QuickEN").Caption = lesson("quickUse")("en"), "Help action"
            Require .Item("QuickENLocal").Caption = lesson("quickUse")(languageKey), "Localized action"
            If lesson("input")(languageKey) <> lesson("input")("en") Then Require .Item("InputENLocal").Caption = lesson("input")(languageKey), "Localized input"
            If lesson("output")(languageKey) <> lesson("output")("en") Then Require .Item("OutputENLocal").Caption = lesson("output")(languageKey), "Localized output"
            Require .Item("InputEN").Caption = registry(id)("Sections")(2)(1), "Help input"
            Require .Item("OutputEN").Caption = registry(id)("Sections")(4)(1), "Help output"
            If registry(id)("Title")(1) <> registry(id)("Title")(secondaryIndex + 2) Then Require .Item("TitleLocal").Top - .Item("TitleEN").Top <= .Item("TitleEN").Height + 2, "Title gap"
        End With
        With chooser.DemoPane.Controls
            Require .Item("BeforePanel").Top < .Item("AfterPanel").Top, "Example panels"
        End With
        Require chooser.ExampleButton.Enabled = (Len(registry(id)("Example")) > 0), "Example availability"
        chooser.ConfirmValidation
        Require chooser.Chosen = id, "Finder confirmation mismatch"
        ValidationRoute = registry(chooser.Chosen)("Route")
        Unload chooser
        Set chooser = Nothing
    Next
    Exit Function
failed:
    reason = id & "|" & languageKey & "|" & Err.Number & "|" & Err.Description
    If Not chooser Is Nothing Then Unload chooser
    ValidationRoute = "ERROR|" & reason
End Function

Public Function ValidationSearch(ByVal term As String, ByVal id As String) As Boolean
    Dim chooser As New ToolFinder
    chooser.Setup "findTools"
    chooser.SearchBox.Value = term
    ValidationSearch = chooser.HasResult(id)
    Unload chooser
End Function

Public Function ValidationUtility(ByVal id As String, ByVal parameters As String) As String
    Dim cfg As Dictionary, chooser As ToolFinder, q As New Dictionary
    Dim msg As String, number As Long, registry As Dictionary, key As Variant
    Require Len(ValidationHome()) > 0, "Isolated validation folder required"
    On Error GoTo failed
    StartEngine
    Select Case id
    Case "I01", "I02", "I15"
        q.Add "mode", "dashboard"
        q.Add "op", "config"
        Set cfg = Answer(q)
        If id = "I02" Then
            cfg("options")("order") = "Sequence"
            cfg("options")("measure") = "Measurement"
        End If
        Dim baselineOptions As Dictionary, optionKey As Variant
        Set baselineOptions = cfg("options")
        If parameters = "reload" Then Require FS.FileExists(PresetPath("QA")), "Missing persisted QA preset"
        If Not FS.FileExists(PresetPath("QA")) Then SaveConfig "QA", cfg
        Set cfg = ValidPreset(ReadText(PresetPath("QA")))
        Require cfg("mode") = "dashboard", "Saved mode"
        If id = "I01" Then
            Require cfg("options").Count = baselineOptions.Count, "Extra preset fields"
            For Each optionKey In baselineOptions.Keys
                Require cfg("options").Exists(optionKey), "Missing saved field"
                Require cfg("options")(optionKey) = baselineOptions(optionKey), "Changed saved setting"
            Next
        End If
        If id = "I15" And parameters = "roundtrip" Then
            q("mode") = "settings"
            Set cfg = Answer(q)
            If Not FS.FileExists(PresetPath("Transfer")) Then SaveConfig "Transfer", cfg
            Dim loadedSettings As Dictionary, opt As Variant
            Set loadedSettings = ValidPreset(ReadText(PresetPath("Transfer")))
            Require loadedSettings("mode") = "settings", "Transfer mode"
            Require loadedSettings("options").Count = cfg("options").Count, "Transfer keys"
            For Each opt In cfg("options").Keys
                Require loadedSettings("options")(opt) = cfg("options")(opt), "Transfer value"
            Next
        ElseIf id = "I15" Then
            Set cfg = ValidPreset(parameters)
        End If
    Case "I05"
        If parameters <> "reload" Then
            If Preference("Favorites") = "" Then
                Set chooser = New ToolFinder
                chooser.Setup "findTools", "H09"
                chooser.PinValidation
                chooser.SearchBox.Value = "A04"
                chooser.PinValidation
                Unload chooser
            End If
        End If
        Set chooser = New ToolFinder
        chooser.Setup "favorites"
        Require chooser.ResultCount = 2 And chooser.HasResult("H09") And chooser.HasResult("A04"), "Favorite missing"
        Set registry = JsonConverter.ParseJson(Asset("Catalog"))
        For number = 0 To 1
            chooser.LanguageBox.ListIndex = number
            Require chooser.ScopeBox.ListIndex = 1 And chooser.ResultCount = 2, "Pin scope"
            Require chooser.LocalName0.ControlTipText = registry("A04")("Title")(number + 2), "Pin translation"
            Require chooser.LocalName1.ControlTipText = registry("H09")("Title")(number + 2), "Pin translation"
        Next
    Case "I06"
        If parameters <> "inspect" Then
            RememberTool "A01"
            RememberTool "E13"
            RememberTool "A01"
        End If
        Set chooser = New ToolFinder
        chooser.Setup "recent"
        If parameters = "inspect" Then
            Require chooser.ResultCount = 4 And chooser.SelectedID = "D01" And Not chooser.HasResult("D02"), "Recent reload"
        Else
            Require chooser.ResultCount = 2 And chooser.SelectedID = "A01", "Recent order"
        End If
    Case "I07"
        Require ValidationSearch("Cpk", "E13") And ValidationSearch("GRR", "F03"), "Alias search"
        Set registry = JsonConverter.ParseJson(Asset("Catalog"))
        Require ValidationSearch(registry("E13")("Title")(2), "E13"), "Vietnamese search"
        Require ValidationSearch(registry("F03")("Title")(3), "F03"), "Chinese search"
    Case "I16"
        RunID = "QA"
        Audit "test", "controlled-error", 701, 1
    Case "I17", "I18"
        If id = "I18" Then ValidateTranslations
        Set registry = JsonConverter.ParseJson(Asset("Catalog"))
        If id = "I17" Then ValidateExampleSet registry
        For Each key In registry.Keys
            Require registry(key)("Guide").Count = 3 And registry(key)("Title").Count = 3, "Guide languages"
        Next
    End Select
    ValidationUtility = "OK"
    GoTo done
failed:
    number = Err.Number
    msg = Err.Description
    ValidationUtility = "ERROR|" & CStr(number) & "|" & msg
done:
    If Not chooser Is Nothing Then Unload chooser
    StopEngine
End Function

Public Function ValidationCancel(ByVal id As String) As String
    Dim chooser As New ToolFinder
    chooser.Setup "group" & Left$(id, 1)
    chooser.SearchBox.Value = id
    Require chooser.SelectedID = id, "Cancel target"
    chooser.CancelValidation
    If Len(chooser.Chosen) = 0 And Not chooser.ExampleRequested Then ValidationCancel = "CANCELLED"
    Unload chooser
End Function

' Secondary boundary checks use the same engine and typed data block as RenderSnapshot.
Public Function ValidationBlock(ByVal payload As String, ByVal panelIndex As Long) As String
    Dim req As Dictionary, block As New Dictionary, meta As Dictionary
    Dim code As Long, reason As String
    On Error GoTo failed
    Require Len(Application.ActiveWorkbook.Path) = 0, "Synthetic workbook only"
    Require Application.ActiveWorkbook.Names("_ETValidation").RefersTo = "=146438", "Missing validation marker"
    Set req = JsonConverter.ParseJson(payload)
    Require req("op") = "feature" Or req("op") = "run", "Invalid boundary request"
    StartEngine
    Set meta = Answer(req)
    block.Add "op", "block"
    block.Add "sheet", panelIndex
    block.Add "start", 0
    ValidationBlock = Query(block)
    StopEngine
    Exit Function
failed:
    code = Err.Number
    reason = Err.Description
    StopEngine
    If code = vbObjectError + 704 Then
        ValidationBlock = "!" & reason
    Else
        Err.Raise code, "ValidationBlock", reason
    End If
End Function

Public Function ValidationPartialMerge() As String
    On Error GoTo rejected
    Dim unused As Range, sample As Range
    Require Application.ActiveWorkbook.Names("_ETValidation").RefersTo = "=146438", "Missing validation marker"
    Set sample = Application.ActiveSheet.Range("A1:A3")
    Require sample.Address = "$A$1:$A$3", "Partial range required"
    Require sample.Cells(2, 1).MergeArea.Address = "$A$2:$B$3", "Merge fixture required"
    ' No destination is writable. Only the exact boundary rejection is accepted.
    ExpandMerged sample, unused
    ValidationPartialMerge = "ACCEPTED"
    Exit Function
rejected:
    ValidationPartialMerge = "ERROR|" & Err.Description
End Function


Private Sub ValidateTranslations()
    Dim saved As Long, idx As Long, data As Variant, i As Long, expected As String
    Dim finder As ToolFinder, reason As String, secondaryIndex As Long, locale As String
    saved = UiLanguage()
    On Error GoTo failed
    With ThisWorkbook.Worksheets("_Strings")
        data = .Range("A1").Resize(.Range("F1").Value2, 4).Value2
    End With
    For idx = 0 To 2
        SetLanguage idx
        Require Preference("Language") = CStr(idx), "Language preference"
        For i = 1 To UBound(data)
            expected = CStr(data(i, idx + 2))
            If Len(expected) = 0 Then expected = CStr(data(i, 2))
            Require Len(expected) > 0 And Tr(CStr(data(i, 1))) = expected, "Label " & data(i, 1)
        Next
    Next
    Dim sampleKey As Variant
    For secondaryIndex = 1 To 0 Step -1
        locale = IIf(secondaryIndex = 1, "zh", "vi")
        Set finder = New ToolFinder
        finder.Setup "findTools"
        finder.SearchBox.Value = "E04"
        finder.LanguageBox.ListIndex = secondaryIndex
        Require Preference("HelpSecondary") = locale And finder.SelectedID = "E04", "Help preference"
        Unload finder
        Set finder = New ToolFinder
        finder.Setup "findTools"
        Require finder.LanguageBox.ListIndex = secondaryIndex, "Help language reload"
        For Each sampleKey In Split("A05 A10 B06 D07 E04 E13 F03 H01", " ")
            finder.SearchBox.Value = CStr(sampleKey)
            Require finder.SelectedID = sampleKey, "Example lookup"
            Require Len(finder.Details.Controls("QuickENLocal").Caption) > 0, "Local guide"
            With finder.Details
                Require .ScrollTop = 0 And .ScrollHeight >= .InsideHeight, "Initial scroll position"
                If .ScrollHeight > .InsideHeight + 2 Then
                    .ScrollTop = .ScrollHeight - .InsideHeight
                    Require .ScrollTop > 0, "Details scroll"
                End If
                Require .Controls("OutputEN").Top + .Controls("OutputEN").Height <= .ScrollHeight, "Output clipped"
            End With
            Require finder.Confirm.Visible And finder.ExampleButton.Visible, "Action bar"
        Next
        Unload finder
        Set finder = Nothing
    Next
    SetLanguage saved
    Exit Sub
failed:
    reason = Err.Description
    SetLanguage saved
    If Not finder Is Nothing Then Unload finder
    Err.Raise 5, , reason
End Sub

Private Sub ValidateExampleSet(ByVal registry As Dictionary)
    Dim samples As Dictionary, lesson As Dictionary, key As Variant, kind As String
    Dim anchor As Worksheet, result As Worksheet, first As Long, wanted As Long, made As Long
    Dim lang As Variant, column As Long, rowData As Collection
    Require Len(ValidationHome()) > 0, "Isolated example test required"
    Set anchor = Application.ActiveSheet
    Require anchor.Parent.Names("_ETValidation").RefersTo = "=146438", "Missing validation marker"
    Set samples = JsonConverter.ParseJson(Asset("Examples"))
    first = anchor.Parent.Sheets.Count
    For Each key In registry.Keys
        Set lesson = JsonConverter.ParseJson(Asset("Help" & key))
        For Each lang In Array("en", "vi", "zh-Hans")
            Require Len(lesson("purpose")(lang)) > 0 And Len(lesson("quickUse")(lang)) > 0, "Help " & key
        Next
        kind = registry(key)("Example")
        If Len(kind) > 0 Then
            anchor.Activate
            Set lesson = JsonConverter.ParseJson(Asset("Training" & key))
            CreateTrainingCopy CStr(key), anchor, result
            Set rowData = lesson("rows")(1)
            For column = 1 To rowData.Count
                Require result.Cells(1, column).Value2 = rowData(column), "Example header " & key
            Next
            wanted = lesson("height")
            Require Selection.Rows.Count = wanted, "Training height " & key
            If (key = "E02" Or key = "F10") And Not lesson.Exists("volume") Then
                Require Selection.Address = result.Range("B1").Resize(wanted, 1).Address, "Measurement " & key
            Else
                Require Selection.Address = result.Range("A1").Resize(wanted, rowData.Count).Address, "Training selection " & key
            End If
            If kind <> "table" And Not lesson.Exists("volume") Then Require IsNumeric(result.Range("B2").Value2) = (kind <> "gage"), "Sample data " & key
            made = made + 1
            Require anchor.Parent.Sheets.Count = first + made And Len(WorkTag(result, "Run")) > 0, "Sample copy " & key
        End If
    Next
    Require registry.Count = 163 And made = 122, "Example coverage"
    anchor.Activate
End Sub

Public Function ValidationReferences(ByVal payload As String) As String
    Dim req As Dictionary, code As Long, reason As String
    On Error GoTo failed
    Require Len(Application.ActiveWorkbook.Path) = 0, "Synthetic workbook only"
    Require Application.ActiveWorkbook.Names("_ETValidation").RefersTo = "=146438", "Validation marker"
    Set req = JsonConverter.ParseJson(payload)
    Require req("op") = "references" And req("formulas").Count <= 10, "Reference test only"
    StartEngine
    ValidationReferences = Query(req)
    StopEngine
    Exit Function
failed:
    code = Err.Number
    reason = Err.Description
    StopEngine
    If code <> vbObjectError + 704 Then Err.Raise code, , reason
    ValidationReferences = "!" & reason
End Function

Public Function ValidationFocus() As String
    Dim view As Object, ctl As Object
    ValidationFocus = "forms=" & VBA.UserForms.Count
    For Each view In VBA.UserForms
        ValidationFocus = ValidationFocus & "|" & view.Name & "/" & view.Visible
        If view.Visible Then
            Set ctl = view.ActiveControl
            If Not ctl Is Nothing Then ValidationFocus = ValidationFocus & "/" & ctl.Name & "/" & ctl.Visible & "/" & ctl.Enabled
        End If
    Next
End Function

Public Function ValidationManual(ByVal id As String, ByVal localeIndex As Long) As String
    Dim view As New ToolFinder
    Require localeIndex = 0 Or localeIndex = 1, "Secondary language"
    view.Setup "findTools", id, localeIndex
    Require view.SelectedID = id And Not view.ExampleButton.Enabled And view.Confirm.Enabled, "Manual example state"
    Require view.LanguageBox.ListIndex = localeIndex And Len(view.Details.Controls("QuickENLocal").Caption) > 0, "Manual language"
    view.ConfirmValidation
    ValidationManual = view.Chosen
    Unload view
End Function

Public Function ValidationPdfCollision(ByVal ws As Worksheet, ByVal token As String, ByVal leaf As String) As String
    Dim root As String, dest As String
    On Error GoTo refused
    Require Len(token) = 32 And Not token Like "*[!a-f0-9]*", "Invalid scratch token"
    Require Len(ws.Parent.Path) = 0 And ws.Parent.Names("_ETValidation").RefersTo = "=146438", "Synthetic workbook required"
    Require leaf = ws.Parent.Name & "_" & ws.Name & ".pdf" And FS.GetFileName(leaf) = leaf, "Bad sentinel"
    root = FS.BuildPath(Environ$("TEMP"), "ETQA_" & token)
    dest = FS.BuildPath(FS.BuildPath(root, "Output"), leaf)
    Require FS.FileExists(FS.BuildPath(root, "validation.marker")) And FS.FileExists(dest), "Sentinel required"
    SavePdf ws, dest
    ValidationPdfCollision = "UNEXPECTED SUCCESS"
    Exit Function
refused:
    ValidationPdfCollision = CStr(Err.Number) & "|" & Err.Source & "|" & Err.Description
End Function

Public Function ValidationUndoAttempt(ByVal ws As Worksheet, ByVal token As String) As String
    On Error GoTo refused
    Require Len(token) = 32 And Not token Like "*[!a-f0-9]*", "Invalid scratch token"
    Require FS.FileExists(FS.BuildPath(FS.BuildPath(Environ$("TEMP"), "ETQA_" & token), "validation.marker")), "Marker required"
    Require Len(ws.Parent.Path) = 0 And (ws.Name = "A" Or ws.Name = "A_01"), "Synthetic workbook required"
    UndoOutput ws
    ValidationUndoAttempt = "RETURNED"
    Exit Function
refused:
    ValidationUndoAttempt = CStr(Err.Number) & "|" & Err.Description
End Function
