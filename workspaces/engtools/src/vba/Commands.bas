Option Explicit
Private Declare PtrSafe Function GetKeyState Lib "user32" (ByVal keyCode As Long) As Integer
Private lastConfig As Dictionary
Private busy As Boolean
Private scratchRoot As String
Private ribbonUI As Office.IRibbonUI
Private workspaceMask As String
Private snapshotSheet As Worksheet
Private snapshotAddress As String
Private snapshotImage As String
Private runBooks As New Collection
Private runIndexes As New Collection
Private tipData As Dictionary
Private tipLocale As String
Private tipTitles As Dictionary

Public Sub RefreshTips()
    tipLocale = "vi"
    On Error GoTo unavailable
    If Preference("HelpSecondary") = "zh" Then tipLocale = "zh-Hans"
    If Not ribbonUI Is Nothing Then ribbonUI.Invalidate
unavailable:
End Sub

Public Function TipValue(ByVal controlID As String, ByVal tag As String, ByVal expanded As Boolean, Optional ByVal locale As String = "") As String
    Dim key As String, record As Dictionary
    On Error GoTo unavailable
    TipValue = controlID
    If Not tipTitles Is Nothing Then
        If tipTitles.Exists(controlID) Then TipValue = tipTitles(controlID)
    End If
    key = tag
    If Not key Like "[A-I]##" Then key = tipData("controlToKey")(controlID)
    Set record = tipData("toolsAndControls")(key)
    TipValue = record("screenTip")
    If Len(locale) = 0 Then locale = tipLocale
    If expanded Then TipValue = record("superTip")(locale)
unavailable:
End Function

Public Sub HelpScreenTip(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    result = TipValue(ctl.Id, ctl.Tag, False)
End Sub
Public Sub HelpSuperTip(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    result = TipValue(ctl.Id, ctl.Tag, True)
End Sub

Public Function ValidationTips() As Long
    Dim id As Variant, mapping As Dictionary, entry As Dictionary, key As String, locale As Variant
    If tipData Is Nothing Then Set tipData = JsonConverter.ParseJson(Asset("Tips"))
    Set mapping = tipData("controlToKey")
    For Each id In mapping.Keys
        key = mapping(id)
        Set entry = tipData("toolsAndControls")(key)
        Require TipValue(id, "", False) = entry("screenTip"), "ScreenTip " & id
        For Each locale In Array("vi", "zh-Hans")
            Require TipValue(id, "", True, locale) = entry("superTip")(locale), "SuperTip " & id
            If key Like "[A-I]##" Then Require TipValue(id, key, True, locale) = entry("superTip")(locale), "Tool tip " & id
        Next
    Next
    ValidationTips = mapping.Count
End Function

Private Function WorkspaceBits() As String
    If Len(workspaceMask) = 0 Then
        workspaceMask = Preference("RibbonTabs")
        If Len(workspaceMask) <> 4 Or workspaceMask Like "*[!01]*" Then workspaceMask = "0000"
    End If
    WorkspaceBits = workspaceMask
End Function

Public Sub WorkspaceState(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    Dim idx As Long
    idx = CLng(Right$(ctl.Id, 1))
    If ctl.Id Like "uiLang#" Then
        result = (UiLanguage() = idx)
    Else
        result = (Mid$(WorkspaceBits(), idx + 1, 1) = "1")
    End If
End Sub

Private Sub ApplyWorkspace(ByVal bits As String)
    Require Len(bits) = 4 And Not bits Like "*[!01]*", "Invalid workspace"
    SavePreference "RibbonTabs", bits
    workspaceMask = bits
    If Not ribbonUI Is Nothing Then
        ribbonUI.ActivateTab "engTab"
        ribbonUI.Invalidate
    End If
End Sub

Public Sub WorkspaceChoice(ByVal ctl As Office.IRibbonControl)
    ApplyWorkspace ctl.Tag
End Sub

Public Sub ToggleWorkspace(ByVal ctl As Office.IRibbonControl, ByVal pressed As Boolean)
    Dim bits As String, idx As Long
    idx = CLng(Right$(ctl.Id, 1))
    If ctl.Id Like "uiLang#" Then
        If pressed Then SetLanguage idx
        If Not ribbonUI Is Nothing Then ribbonUI.Invalidate
    Else
        bits = WorkspaceBits()
        Mid$(bits, idx + 1, 1) = IIf(pressed, "1", "0")
        ApplyWorkspace bits
    End If
End Sub

Public Sub Loaded(ByVal ui As Office.IRibbonUI)
    Set ribbonUI = ui
    On Error GoTo fallback
    Set tipTitles = ExplorerLabels(1)
    Set tipData = JsonConverter.ParseJson(Asset("Tips"))
fallback:
    RefreshTips
End Sub
Public Sub ButtonLabel(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    ' Excel reads a single & as a keyboard accelerator, so double it.
    result = Replace(Tr(ctl.Id), "&", "&&")
End Sub
Public Sub Enabled(ByVal ctl As Office.IRibbonControl, ByRef result As Variant)
    result = Not busy
    If ctl.Id = "save" Then result = Not busy And Not lastConfig Is Nothing
End Sub
Public Sub Click(ByVal ctl As Office.IRibbonControl)
    If ctl.Tag Like "[A-I]##" Then
        Dispatch "go" & ctl.Tag
    Else
        Dispatch ctl.Id
    End If
End Sub
Public Function Dialog(ByVal heading As String, ByVal hint As String, ByVal content As String, ByVal editable As Boolean) As String
    Dim f As New RunForm
    f.Caption = heading
    f.Hint.Caption = hint
    PrepareEditor f, content
    f.OptionsBox.Locked = Not editable
    f.Confirm.Caption = Tr("Continue")
    f.Dismiss.Caption = Tr("Cancel")
    f.Dismiss.Cancel = True
    f.Confirm.Default = True
    f.Show vbModal
    If Not f.Accepted Then
        Unload f
        Err.Raise 18
    End If
    Dialog = CStr(f.OptionsBox.Value)
    Unload f
End Function
Public Sub PrepareEditor(ByVal f As RunForm, ByVal content As String)
    content = Replace(Replace(content, vbCrLf, vbLf), vbCr, vbLf)
    With f.OptionsBox
        .MultiLine = True
        .EnterKeyBehavior = True
        .WordWrap = False
        .ScrollBars = 3
        .Value = Replace(content, vbLf, vbCrLf)
        .SelStart = 0
        .SelLength = 0
    End With
End Sub
Private Function Configure(ByRef action As String, ByVal saved As String, ByVal src As Range, ByVal chartData As Dictionary, ByVal manual As Boolean) As Dictionary
    Dim q As New Dictionary, config As Dictionary, hint As String, path As String, c As Long
    q.Add "op", "config"
    q.Add "mode", action
    q.Add "nativeForm", True
    path = PresetPath("_defaults")
    If FS.FileExists(path) Then
        Dim defaultsText As String, stored As Dictionary
        defaultsText = ReadText(path)
        On Error GoTo badDefaults
        Set stored = ValidPreset(defaultsText)
        Require stored("mode") = "settings", Tr("Invalid settings")
        On Error GoTo 0
        q.Add "settings", defaultsText
    End If
    If Len(saved) Then q.Add "saved", saved
    Dim headers As New Collection
    If Not chartData Is Nothing Then
        q.Add "headers", chartData("keys")
        q.Add "selection", chartData
        q.Add "manual", manual
    ElseIf Not src Is Nothing Then
        For c = 1 To src.Columns.Count
            Require VarType(src.Cells(1, c).Value2) = vbString, Tr("Headers must be text.")
            headers.Add HeaderKey(src.Cells(1, c).Value2)
        Next
        q.Add "headers", headers
    End If
    Set config = Answer(q)
    If q.Exists("selection") Then q.Remove "selection"
    action = config("mode")
    If config("direct") Then
        Set Configure = config
        Exit Function
    End If
    If action = "settings" Then
        Dim panel As New SettingsForm
        panel.Populate config("options")
        panel.Show vbModal
        If Not panel.Accepted Then
            Unload panel
            Err.Raise 18
        End If
        q.Add "edit", panel.EditText()
        Unload panel
        Set Configure = Answer(q)
        Exit Function
    End If
    If action = "update" Or (config("primary").Count = 0 And config("more").Count = 0) Then
        Set Configure = config
    Else
        Dim picker As New PickerForm
        picker.Setup q, config, src
        SmokeStep "show-picker"
        picker.Show vbModal
        SmokeStep "picker-returned"
        If Not picker.Accepted Then
            Unload picker
            Err.Raise 18
        End If
        Set Configure = picker.Result
        Unload picker
    End If
    Exit Function
badDefaults:
    Err.Raise vbObjectError + 710, "EngTools", Tr("Settings are invalid. Back up and move this file before retrying: ") & path
End Function
Private Function ChoosePreset() As String
    Dim f As Object, list As String
    For Each f In FS.GetFolder(Home("Presets")).Files
        If f.Name Like "P_*.json" And LCase$(f.Name) <> "p__defaults.json" Then list = list & Mid$(f.Name, 3, Len(f.Name) - 7) & vbCrLf
    Next
    ChoosePreset = InputBox(Tr("Enter a preset name") & vbCrLf & Left$(list, 800))
    If Not Len(ChoosePreset) Then Err.Raise 18
End Function
' Noninteractive adapter for a new, unsaved synthetic workbook only.
Public Function ValidationHome() As String
    ValidationHome = scratchRoot
End Function

Public Function ValidationAction(ByVal id As String, ByVal expectedRoute As String, ByVal parameters As String, ByVal token As String) As String
    Dim wb As Workbook, registry As Dictionary, reply As String
    On Error GoTo rejected
    Set wb = Application.ActiveWorkbook
    Require Not busy And Len(wb.Path) = 0 And (wb.ActiveSheet.Name = "A" Or wb.ActiveSheet.Name = "A_01"), "Validation workbook required"
    Require wb.Names("_ETValidation").RefersTo = "=146438", "Missing validation marker"
    Require id Like "[A-I]##", "Invalid tool ID"
    Set registry = JsonConverter.ParseJson(Asset("Catalog"))
    Require registry(id)("Route") = expectedRoute, "Production route mismatch"
    Require Len(token) = 32 And Not token Like "*[!a-f0-9]*", "Invalid scratch token"
    Dim tempRoot As String
    tempRoot = FS.BuildPath(Environ$("TEMP"), "ETQA_" & token)
    Require FS.FolderExists(tempRoot), "Missing isolated folder"
    Require FS.FileExists(FS.BuildPath(tempRoot, "validation.marker")), "Missing isolated marker"
    scratchRoot = tempRoot
    If parameters Like "J##|*" And Len(ExtraActions(id)) Then
        Dispatch "go" & id, True, parameters, reply
        ValidationAction = reply
        scratchRoot = vbNullString
        Exit Function
    End If
    Select Case expectedRoute
    Case "save", "preset", "transfer", "finder", "help"
        ValidationAction = ValidationUtility(id, parameters)
    Case "productivity", "audit", "copyData", "feature", "selectCells", "capability", "dashboard", "pareto", "gage", "design", "spc", "split", "merge", "compare", "stack", "combineOpen", "fish", "undoOutput", _
         "combine", "convertCsv", "pdf", "csv", "history", "navigate", "preview", "testWizard", "aliases", "shortcut", "workflow", "standalone", "refresh", "update"
        Dispatch "go" & id, True, parameters, reply
        ValidationAction = reply
    Case Else
        Err.Raise 5, , "Requires interactive validation"
    End Select
    scratchRoot = vbNullString
    Exit Function
rejected:
    scratchRoot = vbNullString
    ValidationAction = "ERROR|" & CStr(Err.Number) & "|" & Err.Description
End Function

Private Function ActionChoice(ByVal leftKey As String, ByVal rightKey As String) As Long
    Dim dialogBox As New RunForm
    With dialogBox
        .Caption = Tr("EngTools")
        .Height = 104
        .Hint.Visible = False
        .OptionsBox.Visible = False
        .Dismiss.Move 366, 14, 120, 30
        .Dismiss.Caption = Tr("action.cancel")
        .Dismiss.Cancel = True
        .Dismiss.Default = True
        .Confirm.Move 10, 14, 170, 30
        .Confirm.Caption = Tr(leftKey)
        .Alternate.Move 188, 14, 170, 30
        .Alternate.Caption = Tr(rightKey)
        .Alternate.Visible = True
        .Show vbModal
        ActionChoice = vbCancel
        If .Accepted Then ActionChoice = vbYes
        If .SecondChoice Then ActionChoice = vbNo
    End With
    Unload dialogBox
End Function

Private Sub Dispatch(ByVal action As String, Optional ByVal validation As Boolean, Optional ByVal supplied As String, Optional ByRef reply As String)
    Dim sourceBook As Workbook, src As Range, selectionSet As Object, src2 As Range
    Dim q As New Dictionary, config As Dictionary, options As Dictionary, result As Dictionary, files As New Collection
    Dim saved As String, label As String, text As String, folder As String, measure As String, desc As String
    Dim code As Long, origin As String, oldScreen As Boolean, oldEvents As Boolean, oldCancel As Long, acquired As Boolean
    Dim visible As Boolean, flag As Variant, item As Variant, info As String, srcName As String, logPath As String
    Dim chartData As Dictionary, manual As Boolean, tablesOnly As Boolean, traceCap As Boolean
    Dim quick As Boolean, outputTab As Worksheet, anchor As Worksheet, localData As Range, lane As Long
    If busy Then Exit Sub
    manual = GetKeyState(vbKeyShift) < 0
    If validation Then manual = False
    Dim outputKind As String, jump As Range
    busy = True
    On Error GoTo failed
    ResetExports
    RunID = Format$(Now, "yyyymmddhhnnss") & "-" & CStr(CLng(Timer * 100))
    Dim toolID As String, tool As Dictionary, finder As ToolFinder, catalog As Dictionary, parameters As String
openFinder:
    If action Like "go[A-I]##" Or action = "findTools" Or action = "favorites" Or action = "recent" Or action = "center" Or action Like "group[A-I]" Then
        Dim loadExample As Boolean
        If action Like "go[A-I]##" Then
            toolID = Right$(action, 3)
        Else
            Set finder = New ToolFinder
            finder.Setup action
            finder.Show vbModal
            loadExample = finder.ExampleRequested
            toolID = finder.Chosen
            Unload finder
        End If
        If Len(toolID) = 0 Then GoTo cleanup
        Set catalog = JsonConverter.ParseJson(Asset("Catalog"))
        Set tool = catalog(toolID)
        action = tool("Route")
        outputKind = tool("OutputKind")
        If loadExample Then action = "example"
        If validation And supplied Like "J##|*" And Len(ExtraActions(toolID)) Then action = "productivity"
        If Not validation And Not loadExample And action <> "productivity" Then
            If Len(ExtraActions(toolID)) > 0 And manual Then action = "productivity"
        End If
        Require Len(action) > 0, Tr("Invalid settings")
        If action = "finder" Then
            action = "findTools"
            If toolID = "I05" Then action = "favorites"
            If toolID = "I06" Then action = "recent"
            GoTo openFinder
        End If
        If action = "spc" And toolID <> "E02" And toolID <> "E03" Then manual = True
    End If
    If toolID = "B07" And Not validation And Not loadExample Then
        Dim stackChoice As Long
        stackChoice = ActionChoice("action.stack", "action.unstack")
        If stackChoice = vbCancel Then Err.Raise 18
        If stackChoice = vbNo Then action = "unstack"
    End If
    If action = "capability" And Not validation Then
        traceCap = True
        tablesOnly = GetKeyState(vbKeyControl) < 0
        BeginCapTrace
        SmokeStep "start-engine"
    End If
    Set sourceBook = Application.ActiveWorkbook
    If Not sourceBook Is Nothing Then
        If TypeName(Application.ActiveSheet) = "Worksheet" Then Set anchor = Application.ActiveSheet
        If TypeName(Application.Selection) = "Range" Then Set src = Application.Selection
        Set selectionSet = Application.ActiveWindow.SelectedSheets
    End If
    If action = "help" Then
        logPath = Home("Logs") & "EngTools-" & Format$(Date, "yyyymmdd") & ".jsonl"
        If FS.FileExists(logPath) Then info = Right$(ReadText(logPath), 3000)
        text = Dialog(Tr("EngTools"), Tr("EngTools 1.0 - copy only sanitized diagnostics when reporting a problem."), Tr("guide") & vbCrLf & Home("Presets") & vbCrLf & Home("Logs") & vbCrLf & info, False)
        GoTo cleanup
    End If
    StartEngine
    Select Case action
    Case "productivity"
        Require Not anchor Is Nothing And Not src Is Nothing, Tr("Invalid settings")
        Require Not sourceBook.ProtectStructure And Not sourceBook.ReadOnly And (Not anchor.ProtectContents Or toolID = "B14"), Tr("Use a writable workbook with unprotected structure.")
        Require selectionSet.Count = 1 Or toolID = "B17", Tr("Invalid settings")
        oldEvents = Application.EnableEvents
        oldScreen = Application.ScreenUpdating
        oldCancel = Application.EnableCancelKey
        acquired = True
        Application.EnableEvents = False
        Application.EnableCancelKey = xlErrorHandler
        If toolID = "B17" And selectionSet.Count > 1 Then
            PrintBatch src, selectionSet, supplied, validation, jump
            GoTo cleanup
        End If
        ProductivityRun src, toolID, supplied, validation, outputTab
        If Not outputTab Is Nothing Then
            RegisterRun outputTab
            Set jump = outputTab.Cells(1, 1)
        End If
        GoTo cleanup
    Case "example"
        Require Not anchor Is Nothing, Tr("Open a source workbook.")
        Require Len(tool("Example")) > 0, toolID
        oldEvents = Application.EnableEvents
        oldScreen = Application.ScreenUpdating
        oldCancel = Application.EnableCancelKey
        acquired = True
        Application.EnableEvents = False
        CreateTrainingCopy toolID, anchor, outputTab
        GoTo cleanup
    Case "undoOutput"
        Require Not anchor Is Nothing, Tr("Unsafe undo")
        UndoOutput anchor
        GoTo cleanup
    Case "shortcut"
        If validation Then
            label = supplied
        Else
            label = UCase$(Trim$(InputBox(Tr("Shortcut syntax"), "EngTools", "Q")))
            If Len(label) = 0 Then Err.Raise 18
            Require label Like "[A-Z]", Tr("Invalid settings")
            Set finder = New ToolFinder
            finder.Setup "findTools"
            finder.ExampleButton.Visible = False
            finder.Confirm.Caption = Tr("BindTool")
            finder.Show vbModal
            If Len(finder.Chosen) = 0 Then
                Unload finder
                Err.Raise 18
            End If
            label = label & "=" & finder.Chosen
            Unload finder
        End If
        If Len(label) = 0 Then Err.Raise 18
        Require label Like "[A-Z]=[A-I]##", Tr("Invalid settings")
        Require catalog.Exists(Right$(label, 3)), Tr("Invalid settings")
        Require Len(Preference("Key" & Left$(label, 1))) = 0, Tr("Invalid settings")
        SavePreference "Key" & Left$(label, 1), Right$(label, 3)
        GoTo cleanup
    Case "aliases"
        Require Not anchor Is Nothing, Tr("Open a source workbook.")
        If validation Then label = supplied Else label = InputBox(Tr("Display prefix"))
        If Len(label) = 0 Then Err.Raise 18
        Require Len(label) <= 24 And Not label Like "*[!A-Za-z0-9_-]*", Tr("Invalid settings")
        Dim batch As New Collection, batchItem As Variant, newCopy As Worksheet, batchTarget As Range
        Dim taken As New Dictionary, candidateAlias As String, namedTab As Object
        taken.CompareMode = vbTextCompare
        For Each namedTab In sourceBook.Sheets
            taken(namedTab.Name) = True
            If TypeOf namedTab Is Worksheet Then taken(WorkTag(namedTab, "Alias")) = True
        Next
        For Each batchItem In selectionSet
            Require TypeOf batchItem Is Worksheet, Tr("Invalid settings")
            Require Len(WorkTag(batchItem, "Data")) > 0 And Not batchItem.ProtectContents, Tr("Choose a working sheet")
            candidateAlias = label & batchItem.Name
            Require Not taken.Exists(candidateAlias), Tr("Invalid settings")
            taken.Add candidateAlias, True
            batch.Add batchItem
        Next
        If Not validation Then
            If MsgBox(Tr("Working copy only") & vbCrLf & label & "  /  " & batch.Count, vbOKCancel) <> vbOK Then Err.Raise 18
        End If
        oldEvents = Application.EnableEvents
        oldScreen = Application.ScreenUpdating
        oldCancel = Application.EnableCancelKey
        acquired = True
        Application.EnableEvents = False
        anchor.Select Replace:=True
        For Each batchItem In batch
            StartWork batchItem, outputTab
            Set batchTarget = CopyInputs(batchItem.Range(WorkTag(batchItem, "Data")), outputTab)
            outputTab.CustomProperties.Add "EngTools1Alias", label & batchItem.Name
            RegisterRun outputTab
            Set outputTab = Nothing
        Next
        GoTo cleanup
    Case "convertCsv"
        Require Not anchor Is Nothing, Tr("Open a source workbook.")
        Dim csvSource As String
        If validation Then csvSource = Home("Input") Else csvSource = PickFolder()
        folder = PickFolder()
        IntakeCsv FS.GetFolder(csvSource), files
        Require files.Count > 0, Tr("No matches")
        If Not validation Then
            If MsgBox(Tr("CSV conversion") & " " & files.Count, vbOKCancel) <> vbOK Then Err.Raise 18
        End If
        q.Add "op", "feature"
        q.Add "id", "B15"
        q.Add "files", files
        Set result = Answer(q)
        action = toolID
        Set src = Nothing
        GoTo working
    Case "transfer"
        SettingsTransfer
        GoTo cleanup
    Case "standalone"
        Require Not anchor Is Nothing, Tr("Choose a working sheet")
        ExportStandalone anchor
        GoTo cleanup
    Case "navigate"
        Require Not anchor Is Nothing, Tr("Open a source workbook.")
        If validation Then label = supplied Else label = InputBox(Tr("Sheet name"))
        If Len(label) = 0 Then Err.Raise 18
        Require sourceBook.Worksheets(label).Visible = xlSheetVisible, Tr("Invalid settings")
        sourceBook.Worksheets(label).Activate
        GoTo cleanup
    Case "preview"
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        info = src.Parent.Name & "!" & src.Address & vbCrLf & src.Rows.Count & " x " & src.Columns.Count & vbCrLf & Tr("Working copy only")
        If validation Then reply = info Else MsgBox info, vbInformation, Tr("Preview")
        GoTo cleanup
    Case "refresh"
        Require Not anchor Is Nothing, Tr("Choose a working sheet")
        action = WorkTag(anchor, "Mode")
        Select Case action
        Case "dashboard", "capability", "gage", "pareto"
            Set src = anchor.Range(WorkTag(anchor, "Data"))
            If Len(WorkTag(anchor, "Schema")) = 0 And Not validation Then manual = True
            If Len(WorkTag(anchor, "Schema")) Then
                If WorkTag(anchor, "Schema") <> SchemaKey(src) Then
                    If validation Then Err.Raise 5, , Tr("Remap changed columns before refreshing.")
                    If MsgBox(Tr("Remap changed columns before refreshing."), vbOKCancel) <> vbOK Then Err.Raise 18
                    manual = True
                End If
            End If
        Case Else
            Err.Raise 5, , Tr("Choose a working sheet")
        End Select
    Case "copyData"
        Dim cleanupRanges As Collection
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        Require src.Areas.Count = 1 And src.CountLarge <= 100000, Tr("Select a single rectangular range.")
        action = toolID
        GoTo working
    Case "selectCells"
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        SelectMatching src, toolID, validation
        GoTo cleanup
    Case "history"
        Require Not anchor Is Nothing, Tr("Open a source workbook.")
        reply = BrowseSheets(sourceBook, toolID = "B09", validation, supplied)
        GoTo cleanup
    Case "feature", "testWizard"
        Dim changes As Collection, changeItem As Variant, references As Dictionary
        If action = "testWizard" Then
            Dim pairing As Long
            If validation Then
                If supplied = "cancel" Then Err.Raise 18
                pairing = IIf(supplied = "paired", vbYes, vbNo)
            Else
                pairing = ActionChoice("action.paired", "action.welch")
            End If
            If validation Then supplied = ""
            Select Case pairing
            Case vbYes: toolID = "G04"
            Case vbNo: toolID = "G03"
            Case Else: Err.Raise 18
            End Select
        End If
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        Set src = Selected(src)
        If validation Then
            parameters = supplied
        ElseIf toolID = "D13" Or toolID = "G12" Or toolID = "H11" Then
            Dim choices As String
            If toolID = "D13" Then choices = "mean / proportion"
            If toolID = "G12" Then choices = "independent / paired / kruskal"
            If toolID = "H11" Then choices = "location / grid|xmin|ymin|width|height|columns|rows"
            parameters = InputBox(choices, tool("Title")(1), Split(choices, " ")(0))
            If Len(parameters) = 0 Then Err.Raise 18
            If toolID = "H11" Then Require parameters = "location" Or Left$(parameters, 5) = "grid|", Tr("Invalid settings")
        ElseIf Len(tool("Parameters")) > 0 Then
            parameters = InputBox(tool("Guide")(UiLanguage() + 1) & vbCrLf & CStr(tool("Parameters")), tool("Title")(UiLanguage() + 1), tool("Parameters"))
            If Len(parameters) = 0 Then Err.Raise 18
        End If
        q.Add "op", "feature"
        q.Add "id", toolID
        q.Add "params", parameters
        q.Add "a", Capture(src, False, "")
        If toolID = "A09" Or toolID = "A12" Then
            If IsNull(src.HasFormula) Or src.HasFormula Then
                Set references = LocalReferences(src, "keep")
                Require Not references Is Nothing, Tr("Invalid settings")
                Require references("unresolved").Count = 0, Tr("Invalid settings")
                Dim protectedCells As New Dictionary
                For Each changeItem In references("formulas")
                    protectedCells.Add CStr(changeItem(1) - src.Row - 1) & ":" & CStr(changeItem(2) - src.Column), True
                Next
                q.Add "formulaCells", protectedCells
            End If
        End If
        If toolID = "A02" Or toolID = "A03" Or toolID = "B05" Or (toolID = "H10" And src.Columns.Count = 11) Then
            If validation Then Set src2 = sourceBook.Worksheets("Lookup").UsedRange Else Set src2 = PickSecond()
            q.Add "b", Capture(src2, False, "")
        End If
        Set result = Answer(q)
        action = toolID
        GoTo working
    Case "audit"
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        Require src.Areas.Count = 1 And src.CountLarge <= 100000, Tr("Select a single rectangular range.")
        If toolID = "C09" And Not sourceBook.ProtectStructure Then
            Require Application.CalculationState = xlDone And Application.Calculation <> xlCalculationManual, "Recalculate in automatic mode before freezing"
            Dim frozenCell As Range
            For Each frozenCell In src.Cells
                Require Not frozenCell.HasArray, "Array formula cannot be frozen"
                If Val(Application.Version) >= 16 Then Require Not IsSpillCell(frozenCell), "Spill range cannot be frozen"
            Next
        End If
        If toolID = "C10" Then
            If validation Then
                Set references = LocalReferences(src, "absolute")
                Require Not references Is Nothing, Tr("No matches")
                Set changes = references("formulas")
            Else
                Set changes = ReferencePreview(src)
            End If
        End If
        action = toolID
        GoTo working
    Case "samples"
        Require Not sourceBook Is Nothing, Tr("Open a source workbook.")
        Require TypeName(Application.ActiveSheet) = "Worksheet", Tr("Choose a data workbook.")
        Dim samplePanel As New SampleForm, sampleCode As String, seedValue As Long, sampleAnchor As Worksheet
        Set sampleAnchor = Application.ActiveSheet
        samplePanel.Show vbModal
        If Not samplePanel.Accepted Then
            Unload samplePanel
            Err.Raise 18
        End If
        sampleCode = samplePanel.Kind
        seedValue = samplePanel.Seed
        Unload samplePanel
        MakeSample sampleAnchor, sampleCode, seedValue
        GoTo cleanup
    Case "spc"
        If toolID = "F10" Then
            Dim baseCount As Variant
            Require Not src Is Nothing, Tr("Select a table with headers first.")
            Require src.Columns.Count = 1 And src.Rows.Count > 3, "Select one reference column with header"
            If validation Then
                baseCount = 20
            Else
                baseCount = Application.InputBox(Tr("Number of baseline readings (exclude header)"), "F10", Type:=1)
                If VarType(baseCount) = vbBoolean Then Err.Raise 18
            End If
            Require baseCount = Int(baseCount) And baseCount >= 2 And baseCount < src.Rows.Count - 1, "Check baseline"
            BuildLive src, 0, 1, True, False, CLng(baseCount)
            GoTo cleanup
        End If
        If validation Then
            If toolID = "E02" Or toolID = "E03" Then
                BuildLive src, 0, src.Columns.Count, True
                GoTo cleanup
            End If
            manual = True
        End If
        Require Not sourceBook Is Nothing, Tr("Open a source workbook.")
        If Not manual Then
            If LiveDialog(src) Then GoTo cleanup
            manual = True
            Set sourceBook = src.Parent.Parent
        End If
    Case "rangePdf", "rangeCsv"
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        Require src.Areas.Count = 1, Tr("Select a single rectangular range.")
        Dim singleSheet As New Collection
        singleSheet.Add src.Parent
        BatchExport singleSheet, action = "rangePdf", src
        GoTo cleanup
    Case "pdf", "csv"
        Require Not sourceBook Is Nothing, Tr("Open a source workbook.")
        BatchExport selectionSet, action = "pdf"
        GoTo cleanup
    Case "save"
        label = InputBox(Tr("Enter a preset name"))
        Require LCase$(label) <> "_defaults", Tr("Use a different preset name.")
        If Len(label) Then SaveConfig label, lastConfig
        GoTo cleanup
    Case "newrun"
        Select Case MsgBox(Tr("Yes for Inspection Summary, No for Clean Data."), vbYesNoCancel)
        Case vbYes: action = "inspect"
        Case vbNo: action = "clean"
        Case Else: GoTo cleanup
        End Select
    Case "preset"
        label = ChoosePreset()
        Require LCase$(label) <> "_defaults", Tr("Use a different preset name.")
        saved = ReadText(PresetPath(label))
        action = ValidPreset(saved)("mode")
        Require action <> "settings", Tr("Invalid preset schema")
        Select Case action
        Case "bom", "oee", "tolerance", "spec", "convert"
            Err.Raise 5, , Tr("Invalid preset schema")
        End Select
    End Select
    Select Case action
    Case "design", "workflow", "settings", "combine", "combineOpen"
        Set src = Nothing
    Case Else
        Require Not src Is Nothing, Tr("Select a table with headers first.")
        SmokeStep "validate-selection"
        Set src = Selected(src)
        If action = "capability" Or action = "spc" Or action = "dashboard" Then
            Require src.Rows.Count < src.Parent.Rows.Count And src.Columns.Count < src.Parent.Columns.Count, Tr("Select the data rectangle only, without entire columns or rows.")
        End If
    End Select
    If action = "update" Then
        If validation Then
            If Len(supplied) = 0 Then supplied = "A_01"
            Require supplied Like "A_##", "Invalid history"
            Set src2 = sourceBook.Worksheets(supplied).UsedRange
        Else
            Set src2 = PickSecond()
        End If
        Dim oldBook As Workbook, frozen As Worksheet, history As Range, firstRow As Long
        Set oldBook = src2.Parent.Parent
        Dim frozenConfig As Range
        Set frozen = src2.Parent
        If Len(WorkTag(frozen, "Frozen")) > 0 Then
            Set frozenConfig = frozen.Range(WorkTag(frozen, "Frozen"))
            Set src2 = frozen.Range(WorkTag(frozen, "Baseline"))
            Dim historyAddress As String
            historyAddress = WorkTag(frozen, "History")
            If Len(historyAddress) = 0 Then historyAddress = WorkTag(frozen, Tr("History"))
            Require Len(historyAddress) > 0, Tr("Select a frozen EngTools report.")
            Set history = frozen.Range(historyAddress)
        Else
            Set frozenConfig = oldBook.Worksheets(Tr("Frozen")).Range("A1:D2")
            Set src2 = oldBook.Worksheets(Tr("Baseline")).Range("A1").Resize(CLng(frozenConfig.Cells(2, 2).Value2) + 1, src.Columns.Count)
            Set history = oldBook.Worksheets(Tr("History")).Range("A1").Resize(CLng(frozenConfig.Cells(2, 3).Value2) + 1, src.Columns.Count)
        End If
        saved = frozenConfig.Cells(2, 1).Value2
        Require ValidPreset(saved)("mode") = "update", Tr("Select a frozen EngTools report.")
        Require src2.Rows.Count = frozenConfig.Cells(2, 2).Value2 + 1 And history.Rows.Count = frozenConfig.Cells(2, 3).Value2 + 1, Tr("Invalid settings")
        firstRow = CLng(frozenConfig.Cells(2, 4).Value2)
    End If
    If Not src Is Nothing Then
        srcName = sourceBook.Name & " / " & src.Parent.Name & "!" & src.Address
        flag = src.EntireRow.Hidden
        If IsNull(flag) Or flag Then
            Select Case ActionChoice("action.all_rows", "action.visible_rows")
            Case vbNo: visible = True
            Case vbCancel: GoTo cleanup
            End Select
        End If
        srcName = srcName & IIf(visible, Tr(" visible only"), Tr(" all rows"))
        If Len(saved) = 0 Then
            Select Case action
            Case "spc", "dashboard", "capability", "pareto", "gage"
                SmokeStep "capture"
                Set chartData = ChartSelection(src, visible, action)
            End Select
        End If
    End If
    SmokeStep "configure"
    If validation Then
        Dim probe As New Dictionary, overrides As Dictionary, fieldKey As Variant
        probe.Add "op", "config"
        probe.Add "mode", action
        probe.Add "nativeForm", True
        If Not chartData Is Nothing Then
            probe.Add "headers", chartData("keys")
            probe.Add "selection", chartData
        End If
        If Len(saved) > 0 Then probe.Add "saved", saved
        Set config = Answer(probe)
        If Len(supplied) > 0 And action <> "update" Then
            Set overrides = JsonConverter.ParseJson(supplied)
            For Each fieldKey In overrides.Keys
                Require config("options").Exists(fieldKey), "Unknown test option"
                config("options")(fieldKey) = overrides(fieldKey)
            Next
        End If
    Else
        Set config = Configure(action, saved, src, chartData, manual)
    End If
    Set options = config("options")
    If action = "settings" Then
        SaveConfig "_defaults", config
        GoTo cleanup
    End If
    q.Add "op", "run"
    q.Add "mode", action
    q.Add "name", label
    q.Add "options", options
    If Not src Is Nothing Then
        If chartData Is Nothing Then
            If options.Exists("measure") Then measure = options("measure")
            Set chartData = Capture(src, visible, measure)
        End If
        q.Add "a", chartData
        q.Add "source", srcName
    End If
    Select Case action
    Case "update"
        Dim baseData As Dictionary, oldData As Dictionary
        Set baseData = Capture(src2, False, measure)
        baseData.Remove "ids"
        baseData.Add "first", firstRow - 1
        Set oldData = Capture(history, False, measure)
        q.Add "b", baseData
        q.Add "history", oldData
    Case "compare", "merge", "bom"
        If validation Then Set src2 = sourceBook.Worksheets("Lookup").UsedRange Else Set src2 = PickSecond()
        q.Add "b", Capture(src2, False, measure)
        If toolID = "B12" Then
            Dim snapshotNow As String
            Require src.CountLarge <= 100000, "Snapshot too large"
            snapshotNow = JsonConverter.ConvertToJson(chartData) & "|" & JsonConverter.ConvertToJson(FormulaMap(src))
            If snapshotSheet Is src.Parent And snapshotAddress = src.Address Then
                If snapshotImage <> snapshotNow Then
                    If validation Then Err.Raise 5, , Tr("Original drift")
                    If MsgBox(Tr("Original drift"), vbOKCancel Or vbExclamation) <> vbOK Then Err.Raise 18
                End If
            End If
            q.Add "beforeFormulas", FormulaMap(src)
            q.Add "afterFormulas", FormulaMap(src2)
        End If
    Case "combineOpen"
        Dim selectedSheet As Worksheet, selectedData As Dictionary, sourceArea As Range
        Require Not sourceBook Is Nothing, Tr("Select the sheets to combine first.")
        Dim selectedNames As New Dictionary, selectedMember As Object
        For Each selectedMember In selectionSet
            selectedNames.Add selectedMember.Name, True
        Next
        For Each selectedSheet In sourceBook.Worksheets
            If Not selectedNames.Exists(selectedSheet.Name) Then GoTo skipInput
            If Len(WorkTag(selectedSheet, "Run")) > 0 Then GoTo skipInput
            If selectedSheet.ListObjects.Count = 1 Then
                Set sourceArea = Selected(selectedSheet.ListObjects(1).Range)
            Else
                Set sourceArea = selectedSheet.UsedRange
                Require sourceArea.CountLarge > 1 And sourceArea.CountLarge <= 3000000, Tr("Check selected sheet bounds.")
                If Not validation Then
                    If MsgBox(selectedSheet.Name & " " & sourceArea.Address & vbCrLf & Tr("Confirm this rectangle includes one header row."), vbOKCancel) <> vbOK Then Err.Raise 18
                End If
            End If
            Set selectedData = Capture(sourceArea, False, "")
            selectedData.Add "name", selectedSheet.Name
            files.Add selectedData
skipInput:
        Next
        Require files.Count > 0, Tr("Select the sheets to combine first.")
        q.Add "files", files
    Case "combine", "workflow"
        If action = "workflow" Then
            q.Add "saved", ReadText(PresetPath(options("preset")))
            For Each item In Split(options("steps"), "|")
                Audit "workflow", "validate-" & item, 0, 0
            Next
        End If
        Dim intakePath As String
        If validation Then intakePath = Home("Input") Else intakePath = PickFolder()
        Intake FS.GetFolder(intakePath), options("recursive") = "yes", files
        q.Add "files", files
    End Select
    Select Case action
    Case "capability", "dashboard", "pareto", "gage"
        quick = Not manual And Not tablesOnly And Len(saved) = 0
    End Select
    If options.Exists("freeze") Then
        If options("freeze") = "yes" Then quick = False
    End If
    If quick Then
        q.Add "quick", True
        q.Add "linked", True
    End If
    If tablesOnly Then q.Add "tablesOnly", True
    SmokeStep "calculate"
    Set result = Answer(q)
    SmokeStep "calculated"
    If action <> "update" Then Set lastConfig = config
    Select Case action
    Case "spc", "capability", "dashboard", "pareto", "design", "gage", "fish"
        ' No separate preview for interactive analysis.
    Case "update"
        If Not validation Then
            If MsgBox(srcName & vbCrLf & result("preview"), vbOKCancel Or vbInformation, Tr("Chart review")) <> vbOK Then Err.Raise 18
        End If
    Case Else
        If Not validation Then text = Dialog(Tr("Preview"), Tr("Review proposed output. Continue to generate or Cancel to keep only the validated configuration."), srcName & vbCrLf & result("preview"), False)
    End Select
    If action = "split" Then
        If options("files") = "yes" Then folder = PickFolder()
    End If
    If action = "workflow" Then
        If InStr(options("steps"), "pdf") Then folder = PickFolder()
    End If
working:
    oldScreen = Application.ScreenUpdating
    oldEvents = Application.EnableEvents
    oldCancel = Application.EnableCancelKey
    acquired = True
    Application.EnableCancelKey = xlErrorHandler
    Application.ScreenUpdating = False
    Application.EnableEvents = False
    If Not src Is Nothing Then Set anchor = src.Parent
    Require Not anchor Is Nothing, Tr("Open a source workbook.")
    lane = 1
    If Not src Is Nothing Then
        lane = src.Column + src.Columns.Count + 2
        Require lane + 13 <= anchor.Columns.Count, Tr("Report exceeds worksheet capacity")
        If toolID = "B13" Then Set cleanupRanges = CleanupNames(src)
        If toolID = "C11" Then Set references = LocalReferences(src, "trace")
        If toolID <> "C10" Then
            If IsNull(src.HasFormula) Or src.HasFormula Then
                If src.CountLarge <= 100000 And toolID <> "A10" And toolID <> "C09" Then
                    If references Is Nothing Then Set references = LocalReferences(src, "keep")
                    If Not references Is Nothing Then
                        If references("unresolved").Count = 0 Then Set changes = references("formulas")
                    End If
                End If
                If changes Is Nothing Then
                    Require toolID <> "B13", "Cleanup cannot preserve an array, circular, external or unsupported formula."
                    If Not validation Then
                        If MsgBox(Tr("Copy calculated values only?"), vbOKCancel Or vbInformation) <> vbOK Then Err.Raise 18
                    End If
                End If
            End If
        End If
    End If
    If sourceBook.Windows(1).SelectedSheets.Count > 1 Then anchor.Select Replace:=True
    StartWork anchor, outputTab
    If Not src Is Nothing Then Set localData = CopyInputs(src, outputTab)
    If toolID = "C09" Then
        For Each frozenCell In src.Cells
            outputTab.Range(frozenCell.Address).NumberFormat = frozenCell.NumberFormat
        Next
    End If
    If Not changes Is Nothing Then
        For Each changeItem In changes
            With outputTab.Cells(changeItem(1), changeItem(2))
                .NumberFormat = "General"
                .Formula = changeItem(3)
            End With
        Next
        localData.Calculate
    End If
    If toolID = "C11" Then
        TraceReferences outputTab, lane, references
    ElseIf toolID = "A10" Then
        ExpandMerged src, localData
    ElseIf toolID = "B13" Then
        localData.ClearFormats
        ApplyCleanupNames outputTab, cleanupRanges
    ElseIf toolID Like "C##" Or toolID = "A16" Then
        AuditArea src, outputTab, lane, toolID
    ElseIf quick Then
        RenderQuick result, outputTab, action, localData, q, lane
        If toolID = "I12" Then
            Require localData.Row + localData.Rows.Count <= outputTab.Rows.Count, Tr("Report exceeds worksheet capacity")
            outputTab.Cells(localData.Row + localData.Rows.Count, localData.Column).Value2 = Tr("LiveDependency")
        ElseIf toolID = "F16" Then
            With outputTab.Cells(2, lane + 8)
                .FormulaR1C1 = "=IF(R2C[-7]>=SUM(R3C[-7]:R4C[-7]),""" & Tr("RepeatabilityReview") & """,""" & Tr("OperatorReview") & """)"
                .Resize(4, 4).Merge
                .WrapText = True
            End With
        End If
    Else
        Dim fishLane As Long, fishRows As Long
        RenderSnapshot result, outputTab, lane, tablesOnly, folder, fishLane, fishRows
    End If
    If action = "G03" Or action = "G04" Then
        outputTab.Cells(5, lane).Value2 = IIf(action = "G03", "Welch: independent groups, unequal variances, approximately normal measurements", "Paired B - A: matched rows, independent pairs, approximately normal differences")
        outputTab.Cells(5, lane).Resize(1, 6).Merge
        outputTab.Cells(5, lane).WrapText = True
        outputTab.Rows(5).RowHeight = 40
    End If
    If outputKind <> "" And outputKind <> "direct" And Not outputTab Is Nothing Then
        Set jump = StyleOutput(outputTab, localData, lane, outputKind, quick, toolID)
    End If
    If fishLane > 0 Then
        DrawFish outputTab, fishRows, fishLane
        PageFish outputTab, fishLane
    End If
    FloatCharts outputTab
    If Not localData Is Nothing Then
        Select Case action
        Case "dashboard", "capability", "gage", "pareto"
            If Len(SchemaKey(localData)) <= 250 Then outputTab.CustomProperties.Add "EngTools1Schema", SchemaKey(localData)
        End Select
    End If
    outputTab.CustomProperties.Add "EngTools1Mode", action
    SmokeStep "rendered"
    If action = "workflow" Then
        If Len(folder) Then SavePdf outputTab, FreeFileName(folder, "EngTools_" & RunID, ".pdf")
        For Each item In Split(options("steps"), "|")
            Audit "workflow", item, 0, files.Count
        Next
    End If
    RegisterRun outputTab
    RememberOutput outputTab
    If toolID = "B12" Then
        Set snapshotSheet = src.Parent
        snapshotAddress = src.Address
        snapshotImage = snapshotNow
    End If
    If Not validation Then Audit action, "complete", 0, 1
    If Not validation Or Len(ValidationHome()) > 0 Then
        If Len(toolID) > 0 Then RememberTool toolID
    End If
    GoTo cleanup
failed:
    code = Err.Number
    origin = Err.Source
    desc = Err.Description
cleanup:
    On Error Resume Next
    If Not outputTab Is Nothing Then FinishTab outputTab, code, oldEvents, oldScreen
    If code <> 0 And Not anchor Is Nothing Then anchor.Activate
    SmokeStep "restore-excel"
    If acquired Then
        Application.EnableEvents = oldEvents
        Application.ScreenUpdating = oldScreen
        Application.EnableCancelKey = oldCancel
    End If
    SmokeStep "release-engine"
    StopEngine
    SmokeStep "ribbon"
    busy = False
    If Not ribbonUI Is Nothing Then ribbonUI.Invalidate
    On Error GoTo 0
    If code = 0 And Not jump Is Nothing Then ShowOutput jump, sourceBook
    If validation Then
        If code = 0 Then
            If Len(reply) = 0 Then reply = "OK"
        Else
            reply = "ERROR|" & CStr(code) & "|" & origin & " " & desc
        End If
        Exit Sub
    End If
    If traceCap Then EndCapTrace code
    If code <> 0 Then Audit action, "exit", code, 0
    If code <> 0 And code <> 18 Then
        If InStr(desc, "\") Or InStr(desc, "://") Then desc = CachedLabel("output.review")
        If action = "undoOutput" Then desc = CachedLabel("output.undo_blocked")
        MsgBox Replace(Replace(CachedLabel("output.error"), "{code}", CStr(code)), "{reason}", desc) & ExportNote(code), vbExclamation, "EngTools"
    End If
End Sub

Public Sub IndexOutput(ByVal ws As Worksheet)
    Dim records As Dictionary
    On Error GoTo unavailable
    Set records = SessionIndex(ws.Parent)
    records(WorkTag(ws, "Run")) = ws.Name
    If records.Count > 100 Then records.Remove records.Keys()(0)
    Exit Sub
unavailable:
    Audit "history", "index", Err.Number, 0
End Sub

Private Function SessionIndex(ByVal wb As Workbook) As Dictionary
    Dim openBook As Workbook, alive As Boolean, i As Long, records As Dictionary
        For i = runBooks.Count To 1 Step -1
            alive = False
            For Each openBook In Application.Workbooks
                If openBook Is runBooks(i) Then alive = True
            Next
            If Not alive Then
                runBooks.Remove i
                runIndexes.Remove i
            ElseIf wb Is runBooks(i) Then
                Set records = runIndexes(i)
            End If
        Next
        If records Is Nothing Then
            Set records = New Dictionary
            runBooks.Add wb
            runIndexes.Add records
        End If
    Set SessionIndex = records
End Function

Private Function BrowseSheets(ByVal wb As Workbook, ByVal indexOnly As Boolean, ByVal testing As Boolean, ByVal request As String) As String
    Dim ws As Worksheet, records As Dictionary, targets As New Collection, key As Variant
    Dim openBook As Workbook, alive As Boolean, i As Long, title As String, address As String
    If Not indexOnly Then
        Set records = SessionIndex(wb)
        For Each ws In wb.Worksheets
            key = WorkTag(ws, "Run")
            If Len(key) And Not records.Exists(key) Then records.Add key, ws.Name
        Next
        Do While records.Count > 100
            records.Remove records.Keys()(0)
        Loop
        For Each key In records.Keys
            alive = False
            For Each ws In wb.Worksheets
                If WorkTag(ws, "Run") = key And ws.Visible = xlSheetVisible Then alive = True
            Next
            If Not alive Then BrowseSheets = BrowseSheets & records(key) & "   Unavailable" & vbCrLf
        Next
    End If
    For Each ws In wb.Worksheets
        If ws.Visible = xlSheetVisible Then
            If indexOnly Or Len(WorkTag(ws, "Run")) > 0 Then
                targets.Add ws
                address = "'" & Replace(ws.Name, "'", "''") & "'!$A$1"
                Require wb.Worksheets(ws.Name).Range("A1").Parent Is ws, "Invalid target"
                BrowseSheets = BrowseSheets & targets.Count & ". " & ws.Name & "   " & address & "   " & WorkTag(ws, "Alias") & " " & WorkTag(ws, "Mode") & vbCrLf
            End If
        End If
    Next
    If Not testing Then
        title = IIf(indexOnly, "B09", "I20")
        If Not indexOnly Then title = title & "  (0 = clear local history)"
        request = Dialog(title, "Enter a visible target number", BrowseSheets, False)
        request = InputBox(title)
    End If
    If request = "0" And Not indexOnly Then
        If testing Then
            records.RemoveAll
        ElseIf MsgBox(Tr("Clear this workbook's session history?"), vbYesNo Or vbDefaultButton2) = vbYes Then
            records.RemoveAll
        End If
    ElseIf Len(request) Then
        Require Len(request) <= 6 And Not request Like "*[!0-9]*", "Invalid target"
        i = CLng(request)
        Require i > 0 And i <= targets.Count, "Invalid target"
        Set ws = targets(i)
        Require ws.Visible = xlSheetVisible And ws.Parent Is wb, "Unavailable"
        Application.Goto ws.Range("A1"), True
    End If
End Function

Private Function FormulaMap(ByVal area As Range) As Dictionary
    Dim cell As Range, result As New Dictionary
    Require area.CountLarge <= 100000, "Snapshot too large"
    For Each cell In area.Cells
        If cell.HasFormula Then result.Add CStr(cell.Row) & ":" & CStr(cell.Column - area.Column), cell.Formula
    Next
    Set FormulaMap = result
End Function

Public Function SchemaKey(ByVal area As Range) As String
    Dim field As Range, value As String
    For Each field In area.Rows(1).Cells
        value = CStr(field.Value2)
        SchemaKey = SchemaKey & Len(value) & ":" & value
    Next
End Function
