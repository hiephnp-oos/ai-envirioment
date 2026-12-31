Option Explicit
Public Chosen As String
Public ExampleRequested As Boolean
Private catalog As Dictionary
Private pairText As Dictionary
Private loading As Boolean
Private pins As String
Private recent As String
Private matches As Collection
Private currentIndex As Long
Private firstVisible As Long
Private lastKey As String
Private renders As Long
Private testLayout As Boolean


Private visibleRows As Long
Private pane As Object
Private usable As Single
Private compact As Boolean
Private showingDemo As Boolean
Private secondLang As String

Public Property Get ResultCount() As Long
    ResultCount = matches.Count
End Property

Public Property Get SelectedID() As String
    If currentIndex > 0 Then SelectedID = matches(currentIndex)
End Property

Public Sub Setup(ByVal scope As String, Optional ByVal initialID As String = "", Optional ByVal secondaryIndex As Long = -1)
    loading = True
    Set catalog = JsonConverter.ParseJson(Asset("Catalog"))
    pins = Preference("Favorites")
    recent = Preference("Recent")
    If Len(pins) = 0 Then pins = "|"
    LanguageBox.Style = 2
    LanguageBox.AddItem "VN"
    LanguageBox.AddItem "ZH"
    LanguageBox.ListIndex = IIf(Preference("HelpSecondary") = "zh", 1, 0)
    If secondaryIndex >= 0 Then LanguageBox.ListIndex = secondaryIndex
    If Len(initialID) Then SearchBox.Value = initialID
    ScopeBox.Style = 2
    ResultsBar.Orientation = 0
    ResultsBar.Max = 163
    ResultsBar.SmallChange = 1
    ResultsBar.Min = 0
    Dim ctl As Object
    For Each ctl In Me.Controls
        If TypeName(ctl) = "Label" Then
            ctl.Font.Size = 10
            ctl.ForeColor = RGB(22, 50, 74)
            ctl.WordWrap = True
            ctl.BackStyle = 0
        End If
    Next
    Me.BackColor = RGB(246, 249, 251)
    Heading.ForeColor = RGB(0, 106, 99)
    Details.Caption = ""
    Details.BackColor = vbWhite
    Details.SpecialEffect = 3
    Details.ScrollBars = 2
    Details.KeepScrollBarsVisible = 0
    DemoPane.KeepScrollBarsVisible = 0
    DemoPane.Caption = ""
    DemoPane.SpecialEffect = 3
    DemoPane.BackColor = vbWhite
    Confirm.BackColor = RGB(0, 106, 99)
    Confirm.ForeColor = vbWhite
    Confirm.Font.Bold = True
    SearchTitle.Font.Bold = True
    SearchTitle.ForeColor = RGB(0, 106, 99)
    SearchBox.SpecialEffect = 0
    SearchBox.BorderStyle = 1
    SearchBox.BorderColor = RGB(0, 106, 99)
    SearchBox.Font.Size = 10
    ScopeBox.Font.Size = 10
    SearchBox.TabIndex = 0
    Heading.Font.Size = 13
    Heading.Font.Bold = True
    Confirm.Default = True
    Dismiss.Cancel = True
    For Each ctl In Me.Controls
        If ctl.Name <> "ResultsBar" Then ctl.Font.Name = "Segoe UI"
        If TypeName(ctl) = "CommandButton" Then ctl.Font.Size = 10
        If ctl.Name Like "ListEdge*" Then
            ctl.Caption = ""
            ctl.BackStyle = 1
            ctl.BackColor = RGB(158, 173, 182)
            ctl.Enabled = False
        ElseIf ctl.Name Like "*Heading" And ctl.Name <> "Heading" Then
            ctl.Font.Size = 11
            ctl.Font.Bold = True
            ctl.ForeColor = RGB(0, 106, 99)
        End If
    Next
    FitLayout
    ResultsBar.LargeChange = visibleRows
    SearchBox.TabIndex = 0
    ScopeBox.TabIndex = 1
    LanguageBox.TabIndex = 2
    ResultsBar.TabStop = True
    ResultsBar.TabIndex = 3
    SwitchPane.TabIndex = 4
    PinButton.TabIndex = 5
    ExampleButton.TabIndex = 6
    Confirm.TabIndex = 7
    Dismiss.TabIndex = 8
    Localize
    If scope = "favorites" Then ScopeBox.ListIndex = 1
    If scope = "recent" Then ScopeBox.ListIndex = 2
    If scope Like "group[A-I]" Then ScopeBox.ListIndex = Asc(Right$(scope, 1)) - 62
    loading = False
    RefreshList
End Sub

Private Sub FitLayout(Optional ByVal narrow As Boolean = False)
    Dim w As Single, h As Single, leftW As Single, midW As Single, i As Long, y As Single, total As Single
    If Application.UsableWidth > 0 Then
        Me.Width = Application.Min(IIf(narrow, 620, 996), Application.UsableWidth - 12)
    ElseIf narrow Then
        Me.Width = 620
    End If
    If Application.UsableHeight > 0 Then Me.Height = Application.Min(500, Application.UsableHeight - 12)
    w = Me.InsideWidth - 20
    y = Me.InsideHeight - 36
    h = y - 88
    Require w >= 500 And h >= 100, "Help Center: insufficient visible work area"
    compact = w < 850
    total = w - IIf(compact, 8, 16)
    If compact Then
        leftW = Application.Min(225, Application.Max(170, Round(total * 0.3)))
        midW = total - leftW
    Else
        leftW = Application.Min(230, Application.Max(185, Round(total * 0.22)))
        midW = Round(total * 0.4)
    End If
    Heading.Move 10, 6, w - IIf(compact, 231, 73), 22
    LanguageBox.Move w - 55, 6, 65, 22
    SwitchPane.Move w - 213, 6, 150, 22
    SwitchPane.Visible = compact
    SearchTitle.Move 10, 36, 110, 20
    SearchBox.Move 128, 33, (w - 209) * 0.46, 22
    ScopeBox.Move SearchBox.Left + SearchBox.Width + 8, 33, w - 209 - SearchBox.Width, 22
    CountText.Move w - 65, 36, 75, 20
    visibleRows = Application.Min(10, Int((h - 12) / 32))
    ToolsHeading.Move 10, 61, leftW, 17
    ListEdgeTop.Move 10, 80, leftW, 1
    ListEdgeBottom.Move 10, 79 + h, leftW, 1
    ListEdgeLeft.Move 10, 81, 1, h - 2
    ListEdgeRight.Move 9 + leftW, 81, 1, h - 2
    For i = 0 To 9
        Me.Controls("English" & i).Move 16, 86 + 32 * i, leftW - 30, 16
        Me.Controls("LocalName" & i).Move 16, 102 + 32 * i, leftW - 30, 15
        Me.Controls("English" & i).Visible = False
        Me.Controls("LocalName" & i).Visible = False
    Next
    ResultsBar.Move leftW - 10, 86, 15, h - 12
    Details.Move leftW + 18, 80, midW, h
    If compact Then
        DemoPane.Move Details.Left, 80, midW, h
    Else
        DemoPane.Move Details.Left + midW + 8, 80, total - midW - leftW, h
    End If
    InstructionsHeading.Move Details.Left, 61, midW, 17
    ExampleHeading.Move DemoPane.Left, 61, DemoPane.Width, 17
    PinButton.Move 10, y, w * 0.2, 26
    ExampleButton.Move 16 + w * 0.2, y, w * 0.31, 26
    Dismiss.Move 10 + w * 0.54, y, w * 0.18, 26
    Confirm.Move 10 + w * 0.73, y, w * 0.27, 26
End Sub

Private Sub SwitchPane_Click()
    showingDemo = Not showingDemo
    UpdatePanes
End Sub

Private Sub UpdatePanes()
    Details.Visible = Not compact Or Not showingDemo
    DemoPane.Visible = Not compact Or showingDemo
    InstructionsHeading.Visible = Details.Visible
    ExampleHeading.Visible = DemoPane.Visible
    SwitchPane.Caption = pairText(IIf(showingDemo, "SwitchToInstructions", "SwitchToExample"))
    ToolsHeading.Caption = pairText("ToolsHeading")
    InstructionsHeading.Caption = pairText("InstructionsHeading")
    ExampleHeading.Caption = pairText("ExampleHeading")
End Sub

Private Sub Localize()
    Dim key As Variant
    Set pairText = ExplorerLabels(LanguageBox.ListIndex + 1)
    Me.Caption = "EngTools  /  Help Center"
    ExampleButton.Caption = pairText("Load example")
    Heading.Caption = "EngTools   " & pairText("center") & "   (163)"
    Confirm.Caption = pairText("Run tool")
    Dismiss.Caption = pairText("Cancel")
    SearchTitle.Caption = pairText("SearchTitle")
    SearchBox.ControlTipText = pairText("TypeSearch")
    UpdatePanes
    ScopeBox.Clear
    For Each key In Split("All tools|favorites|recent|groupA|groupB|groupC|groupD|groupE|groupF|groupG|groupH|groupI", "|")
        ScopeBox.AddItem pairText(CStr(key))
    Next
    ScopeBox.ListIndex = 0
End Sub

Private Sub LanguageBox_Change()
    If loading Then Exit Sub
    loading = True
    Dim idx As Long
    idx = ScopeBox.ListIndex
    On Error GoTo failed
    If Not testLayout Then
        SavePreference "HelpSecondary", IIf(LanguageBox.ListIndex = 1, "zh", "vi")
        RefreshTips
    End If
    Localize
    ScopeBox.ListIndex = idx
    loading = False
    RefreshList True
    Exit Sub
failed:
    loading = False
    Err.Raise Err.Number, "Help language", Err.Description
End Sub

Private Sub SearchBox_Change()
    RefreshList
End Sub
Private Sub ScopeBox_Change()
    RefreshList
End Sub
Private Sub RefreshList(Optional ByVal keepView As Boolean = False)
    If loading Then Exit Sub
    Dim id As Variant, item As Dictionary, keys As Variant, ok As Boolean, idx As Long
    idx = ScopeBox.ListIndex
    keys = catalog.Keys
    If idx = 2 Then keys = Split(recent, "|")
    Dim term As String, assigned As String
    term = Trim$(SearchBox.Value)
    If UCase$(term) Like "/[A-Z]" Then
        assigned = Preference("Key" & UCase$(Right$(term, 1)))
        If catalog.Exists(assigned) Then term = assigned
    End If
    Dim priorID As String
    priorID = SelectedID
    Set matches = New Collection
    currentIndex = 0
    For Each id In keys
        If catalog.Exists(id) Then
            Set item = catalog(id)
            ok = True
            If idx = 1 Then ok = InStr(pins, "|" & id & "|") > 0
            If idx >= 3 Then ok = Left$(id, 1) = Chr$(62 + idx)
            If ok And InStr(1, item("Search"), term, vbTextCompare) > 0 Then
                matches.Add CStr(id)
                If id = priorID Then currentIndex = matches.Count
            End If
        End If
    Next
    If currentIndex = 0 Then
        If matches.Count Then currentIndex = 1
        keepView = False
    End If
    If keepView Then
        SetViewport firstVisible, True
        RefreshContent
    Else
        ShowResult currentIndex
    End If
End Sub

Public Property Get RenderToken() As Long
    RenderToken = renders
End Property

Private Sub ShowResult(ByVal position As Long)
    If loading Then Exit Sub
    Dim topIndex As Long
    currentIndex = Application.Min(matches.Count, Application.Max(1, position))
    topIndex = firstVisible
    If currentIndex <= topIndex Then topIndex = currentIndex - 1
    If currentIndex > topIndex + visibleRows Then topIndex = currentIndex - visibleRows
    SetViewport topIndex, True
    RefreshContent
End Sub

Private Sub SetViewport(ByVal requested As Long, Optional ByVal repaint As Boolean = False)
    Dim limit As Long, pos As Long, i As Long, n As Long, id As String, item As Dictionary
    Dim primary As Object, secondary As Object, lang As Long, selected As Boolean, bg As Long
    If loading Then Exit Sub
    limit = Application.Max(0, matches.Count - visibleRows)
    pos = Application.Min(limit, Application.Max(0, requested))
    If Not repaint And pos = firstVisible And ResultsBar.Value = pos Then Exit Sub
    On Error GoTo failed
    loading = True
    lang = LanguageBox.ListIndex + 2
    firstVisible = pos
    If ResultsBar.Value > limit Then ResultsBar.Value = pos
    ResultsBar.Max = Application.Max(1, limit)
    ResultsBar.LargeChange = visibleRows
    ResultsBar.Enabled = limit > 0
    ResultsBar.Value = pos
    For i = 0 To visibleRows - 1
        n = firstVisible + i + 1
        Set primary = Me.Controls("English" & i)
        Set secondary = Me.Controls("LocalName" & i)
        primary.Visible = n <= matches.Count
        secondary.Visible = n <= matches.Count And lang > 1
        If n <= matches.Count Then
            id = matches(n)
            Set item = catalog(id)
            selected = n = currentIndex
            bg = IIf(selected, RGB(18, 62, 88), IIf(i Mod 2, RGB(242, 246, 248), vbWhite))
            primary.BackStyle = 1
            primary.BackColor = bg
            primary.ForeColor = IIf(selected, vbWhite, RGB(22, 50, 74))
            primary.Font.Bold = selected
            secondary.Font.Bold = False
            primary.ControlTipText = item("Title")(1)
            secondary.ControlTipText = item("Title")(lang)
            primary.Caption = "  " & item("Title")(1)
            secondary.BackStyle = 1
            secondary.BackColor = bg
            secondary.ForeColor = IIf(selected, RGB(186, 241, 232), RGB(53, 92, 98))
            secondary.Caption = "  " & item("Title")(lang)
            If item("Title")(lang) = item("Title")(1) Then secondary.Caption = ""
            FitName primary
            FitName secondary
        End If
    Next
    CountText.Caption = matches.Count & " / 163"
    loading = False
    Exit Sub
failed:
    loading = False
    Err.Raise Err.Number, "Help viewport", Err.Description
End Sub

Private Sub RefreshContent()
    Dim item As Dictionary, id As String, lang As Long, contentKey As String
    lang = LanguageBox.ListIndex + 2
    id = SelectedID
    contentKey = id & "/" & lang
    PinButton.Caption = IIf(InStr(pins, "|" & id & "|") > 0, pairText("Unpin"), pairText("Pin"))
    If lastKey = contentKey Then Exit Sub
    lastKey = ""
    renders = renders + 1
    Set pane = Details
    usable = Details.InsideWidth - 32
    'Detach visible frame scrollbars before replacing dynamic labels.
    DemoPane.Visible = False
    Details.Visible = False
    DemoPane.ScrollTop = 0
    DemoPane.Controls.Clear
    DemoPane.ScrollHeight = DemoPane.InsideHeight
    Details.ScrollTop = 0
    Details.Controls.Clear
    Details.ScrollHeight = Details.InsideHeight
    SwitchPane.Enabled = currentIndex > 0
    PinButton.Caption = pairText("Pin")
    If currentIndex = 0 Then
        Dim topY As Single
        PinButton.Enabled = False
        Confirm.Enabled = False
        ExampleButton.Enabled = False
        showingDemo = False
        UpdatePanes
        topY = 8
        TextLine topY, pairText("NoTools"), True
        Exit Sub
    End If
    id = SelectedID
    Set item = catalog(id)
    RenderHelp id, item, lang
    UpdatePanes
    PinButton.Enabled = True
    ExampleButton.Enabled = item("Example") <> ""
    PinButton.Caption = IIf(InStr(pins, "|" & id & "|") > 0, pairText("Unpin"), pairText("Pin"))
    Confirm.Enabled = Len(item("Route")) > 0
    lastKey = contentKey
End Sub

Private Function AddText(ByVal value As String, ByVal x As Single, ByVal y As Single, ByVal w As Single, ByVal strong As Boolean, Optional ByVal key As String = "") As Object
    Dim box As MSForms.Label, face As stdole.StdFont, targetWeight As Integer
    Dim sectionHeading As Boolean
    sectionHeading = strong And Len(key) = 0 And w = usable
    If Len(key) = 0 Then key = "part" & pane.Controls.Count
    Set box = pane.Controls.Add("Forms.Label.1", key, True)
    ' Each dynamic label owns its font. Do not edit the font inherited from the frame.
    targetWeight = IIf(strong, 700, 400)
    Set face = New stdole.StdFont
    face.Name = "Segoe UI"
    face.Size = IIf(key = "TitleEN", 15, IIf(sectionHeading, 11, 10))
    face.Weight = targetWeight
    With box
        .ForeColor = IIf(sectionHeading, RGB(0, 106, 99), IIf(Right$(key, 5) = "Local", RGB(53, 92, 98), RGB(22, 50, 74)))
        .BackStyle = 0
        .Left = x
        .Top = y
        .Width = w
        .WordWrap = True
        .Caption = value
        Set .Font = face
        .AutoSize = True
        .AutoSize = False
        .Width = w
        .AutoSize = True
        .AutoSize = False
        .Width = w
        ' Keep the measured role after MSForms has finished sizing the caption.
        If .Font.Weight <> targetWeight Then .Font.Weight = targetWeight
        .Height = Application.Max(14, .Height + 2)
        .ControlTipText = value
    End With
    Set AddText = box
End Function

Private Sub TextLine(ByRef y As Single, ByVal value As String, ByVal strong As Boolean, Optional ByVal key As String = "", Optional ByVal x As Single = 8, Optional ByVal w As Single = 0)
    Dim box As Object
    If w = 0 Then w = usable
    Set box = AddText(value, x, y, w, strong, key)
    y = y + box.Height + 1
End Sub

Private Sub PairLines(ByRef y As Single, ByVal words As Dictionary, ByVal key As String)
    TextLine y, words("en"), False, key
    If words(secondLang) <> words("en") Then TextLine y, words(secondLang), False, key & "Local"
    y = y + 3
End Sub

Private Sub DrawGrid(ByRef y As Single, ByVal x As Single, ByVal block As Dictionary)
    Dim row As Variant, entry As Variant, box As Object, boxes As Collection
    Dim rowIndex As Long, cols As Long, slot As Single, h As Single, w As Single
    Dim merged As Object, endRow As Long, bg As Long
    If block("warning") Then
        Set box = AddText(pairText("PreviewWarning"), x, y, usable, True)
        box.ForeColor = RGB(155, 56, 17)
        y = y + box.Height
    End If
    For Each row In block("grid")
        If row(1) > cols Then cols = row(1)
    Next
    Require cols > 0, "Empty Help grid"
    slot = usable / cols
    For Each row In block("grid")
        Set boxes = New Collection
        rowIndex = rowIndex + 1
        h = 16
        For Each entry In row(2)
            w = slot
            If entry(1) = row(1) - 1 Then w = usable - slot * entry(1)
            Set box = AddText(" " & entry(2), x + slot * entry(1), y, w - 1, rowIndex = 1 Or entry(3))
            box.BackStyle = 1
            bg = IIf(rowIndex = 1, RGB(222, 234, 240), RGB(242, 246, 249))
            If entry(3) Then bg = IIf(block("warning"), RGB(255, 225, 195), RGB(182, 237, 218))
            box.BackColor = bg
            h = Application.Max(h, box.Height)
            boxes.Add box
            If entry(4) > 1 Then
                Set merged = box
                endRow = rowIndex + entry(4) - 1
            End If
        Next
        For Each box In boxes
            box.Height = h
        Next
        y = y + h + 1
        If rowIndex = endRow Then merged.Height = y - merged.Top - 1
    Next
End Sub

Private Sub DrawPlot(ByRef y As Single, ByVal x As Single, ByVal block As Dictionary)
    Dim part As Variant, mark As Object
    Dim ratio As Single
    ratio = usable / 216
    For Each part In block("shapes")
        Set mark = pane.Controls.Add("Forms.Label.1", "plot" & pane.Controls.Count, True)
        mark.Caption = ""
        mark.BackStyle = 1
        mark.BackColor = RGB(0, 117, 112)
        If part(5) = "axis" Then mark.BackColor = RGB(120, 142, 156)
        If part(5) = "accent" Then mark.BackColor = RGB(185, 80, 15)
        mark.Move x + part(1) * ratio, y + part(2) * ratio, part(3) * ratio, part(4) * ratio
    Next
    If block.Exists("marks") Then
        For Each part In block("marks")
            Set mark = pane.Controls.Add("Forms.Label.1", "plot" & pane.Controls.Count, True)
            mark.Caption = part(4)
            mark.BackStyle = 0
            mark.Font.Size = 8
            mark.TextAlign = 2
            mark.Move x + part(1) * ratio, y + part(2) * ratio, part(3) * ratio, 11
        Next
    End If
    y = y + 72 * ratio
    TextLine y, block("description"), False, "", x, usable
End Sub

Private Function DrawPanel(ByVal items As Collection, ByVal x As Single, ByVal y As Single, ByVal headingKey As String, ByVal panelKey As String) As Single
    Dim block As Variant, branch As Variant, box As Object
    Set box = AddText(pairText(headingKey), x, y, usable, True, panelKey)
    box.ForeColor = vbWhite
    box.BackStyle = 1
    box.BackColor = IIf(panelKey = "BeforePanel", RGB(36, 67, 92), RGB(0, 106, 99))
    y = y + box.Height + 2
    For Each block In items
        If block.Exists("title") Then
            TextLine y, block("title")("en") & " / " & block("title")(secondLang), True, "", x, usable
        End If
        Select Case block("type")
        Case "table", "heatmap"
            DrawGrid y, x, block
        Case "chart"
            DrawPlot y, x, block
        Case "fishbone"
            For Each branch In block("branches")
                TextLine y, branch("label") & "  " & ChrW(&H2198) & "  " & branch("cause"), False, "", x, usable
            Next
            TextLine y, ChrW(&H2192) & " " & block("effect") & " (" & block("status") & ")", True, "", x, usable
        End Select
        y = y + 4
    Next
    DrawPanel = y
End Function

Private Sub RenderHelp(ByVal id As String, ByVal item As Dictionary, ByVal lang As Long)
    Dim content As Dictionary, demo As Dictionary, y As Single, leftEnd As Single, rightEnd As Single, edit As Boolean
    secondLang = IIf(lang = 2, "vi", "zh-Hans")
    Set content = JsonConverter.ParseJson(Asset("Help" & id))
    Set demo = content("example")
    y = 8
    TextLine y, item("Title")(1), True, "TitleEN"
    If item("Title")(lang) <> item("Title")(1) Then TextLine y, item("Title")(lang), False, "TitleLocal"
    y = y + 3
    TextLine y, pairText("PurposeLabel"), True
    PairLines y, content("purpose"), "PurposeEN"
    TextLine y, pairText("PreviewSteps"), True
    PairLines y, content("quickUse"), "QuickEN"
    TextLine y, pairText("PreviewInput"), True
    PairLines y, content("input"), "InputEN"
    TextLine y, pairText("ExpectedLabel"), True
    PairLines y, content("output"), "OutputEN"
    FinishPane y
    Set pane = DemoPane
    usable = pane.InsideWidth - 32
    y = 8
    TextLine y, pairText("PreviewHint"), True
    edit = demo("mode") = "before-after"
    y = DrawPanel(demo("before"), 8, y, IIf(edit, "PreviewBefore", "PreviewInput"), "BeforePanel")
    y = DrawPanel(demo("after"), 8, y + 4, IIf(edit, "PreviewAfter", "PreviewResult"), "AfterPanel")
    If demo.Exists("note") Then PairLines y, demo("note"), "NoteEN"
    FinishPane y
End Sub

Private Sub FinishPane(ByVal y As Single)
    pane.ScrollBars = IIf(y + 8 > pane.InsideHeight, 2, 0)
    pane.ScrollHeight = Application.Max(y + 8, pane.InsideHeight)
    pane.ScrollTop = 0
End Sub

Public Property Get PageSize() As Long
    PageSize = visibleRows
End Property

Public Function PreviewContains(ByVal needle As String) As Boolean
    Dim part As Object, frameItem As Object, i As Long
    For i = 1 To 2
        If i = 1 Then Set frameItem = Details Else Set frameItem = DemoPane
        For Each part In frameItem.Controls
            If InStr(part.Caption, needle) > 0 Then PreviewContains = True
        Next
    Next
End Function

Private Sub ResultsBar_Change()
    If loading Then Exit Sub
    SetViewport ResultsBar.Value
End Sub

Private Sub ResultsBar_Scroll()
    ResultsBar_Change
End Sub

Private Sub SearchBox_KeyDown(ByVal KeyCode As MSForms.ReturnInteger, ByVal Shift As Integer)
    If Shift <> 0 Then Exit Sub
    Select Case KeyCode
    Case 38: ShowResult currentIndex - 1
    Case 40: ShowResult currentIndex + 1
    Case 33: ShowResult currentIndex - visibleRows
    Case 34: ShowResult currentIndex + visibleRows
    Case Else: Exit Sub
    End Select
    KeyCode = 0
End Sub

Private Sub English0_Click()
    ShowResult ResultsBar.Value + 1
End Sub
Private Sub LocalName0_Click()
    ShowResult ResultsBar.Value + 1
End Sub
Private Sub English1_Click()
    ShowResult ResultsBar.Value + 2
End Sub
Private Sub LocalName1_Click()
    ShowResult ResultsBar.Value + 2
End Sub
Private Sub English2_Click()
    ShowResult ResultsBar.Value + 3
End Sub
Private Sub LocalName2_Click()
    ShowResult ResultsBar.Value + 3
End Sub
Private Sub English3_Click()
    ShowResult ResultsBar.Value + 4
End Sub
Private Sub LocalName3_Click()
    ShowResult ResultsBar.Value + 4
End Sub
Private Sub English4_Click()
    ShowResult ResultsBar.Value + 5
End Sub
Private Sub LocalName4_Click()
    ShowResult ResultsBar.Value + 5
End Sub
Private Sub PinButton_Click()
    Dim id As String
    id = SelectedID
    If InStr(pins, "|" & id & "|") Then
        pins = Replace(pins, "|" & id & "|", "|")
    Else
        pins = pins & id & "|"
    End If
    SavePreference "Favorites", pins
    RefreshList
End Sub
Private Sub Confirm_Click()
    If currentIndex = 0 Then Exit Sub
    Chosen = SelectedID
    If Me.Visible Then Me.Hide
End Sub
Private Sub Dismiss_Click()
    If Me.Visible Then Me.Hide
End Sub

Private Sub ExampleButton_Click()
    If currentIndex = 0 Then Exit Sub
    ExampleRequested = True
    Chosen = SelectedID
    Me.Hide
End Sub

Public Function HasResult(ByVal id As String) As Boolean
    Dim candidate As Variant
    For Each candidate In matches
        If CStr(candidate) = id Then
            HasResult = True
            Exit Function
        End If
    Next
End Function

Public Sub CancelValidation()
    Dismiss_Click
End Sub

Public Sub ConfirmValidation()
    Confirm_Click
End Sub

Private Sub English5_Click()
    ShowResult ResultsBar.Value + 6
End Sub

Private Sub LocalName5_Click()
    ShowResult ResultsBar.Value + 6
End Sub

Private Sub English6_Click()
    ShowResult ResultsBar.Value + 7
End Sub

Private Sub LocalName6_Click()
    ShowResult ResultsBar.Value + 7
End Sub

Private Sub English7_Click()
    ShowResult ResultsBar.Value + 8
End Sub

Private Sub LocalName7_Click()
    ShowResult ResultsBar.Value + 8
End Sub

Private Sub English8_Click()
    ShowResult ResultsBar.Value + 9
End Sub

Private Sub LocalName8_Click()
    ShowResult ResultsBar.Value + 9
End Sub

Private Sub English9_Click()
    ShowResult ResultsBar.Value + 10
End Sub

Private Sub LocalName9_Click()
    ShowResult ResultsBar.Value + 10
End Sub

Private Sub ResultsBar_KeyDown(ByVal KeyCode As MSForms.ReturnInteger, ByVal Shift As Integer)
    Select Case KeyCode
    Case 36: ShowResult 1
    Case 35: ShowResult matches.Count
    Case Else
        SearchBox_KeyDown KeyCode, Shift
        Exit Sub
    End Select
    KeyCode = 0
End Sub

Private Sub UserForm_QueryClose(Cancel As Integer, CloseMode As Integer)
    If CloseMode = 0 Then
        Cancel = True
        Dismiss_Click
    End If
End Sub

Private Sub FitName(ByVal labelBox As Object)
    Dim w As Single, h As Single, full As String, n As Long
    w = labelBox.Width
    h = labelBox.Height
    full = labelBox.Caption
    n = Len(full)
    labelBox.WordWrap = False
    labelBox.Font.Size = 10
    Do
        labelBox.AutoSize = True
        labelBox.AutoSize = False
        If labelBox.Width <= w Or n <= 1 Then Exit Do
        n = n - 1
        labelBox.Caption = Left$(full, n) & ChrW(&H2026)
    Loop
    labelBox.Width = w
    labelBox.Height = h
End Sub

Public Sub CheckViewport(ByRef issues As String)
    Dim token As Long, pos As Single, demoPos As Single, previous As String
    testLayout = True
    ShowResult 4
    SmokeExpect issues, "A04 selection SelectedID", "A04", SelectedID
    token = renders
    Details.ScrollTop = Application.Min(12, Application.Max(0, Details.ScrollHeight - Details.InsideHeight))
    pos = Details.ScrollTop
    demoPos = DemoPane.ScrollTop
    ResultsBar.Value = 65
    SmokeExpect issues, "UI-03 middle SelectedID", "A04", SelectedID
    SmokeExpect issues, "UI-03 middle renders", token, renders
    SmokeExpect issues, "UI-03 middle firstVisible", 65, firstVisible
    ResultsBar.Value = ResultsBar.Max
    SmokeExpect issues, "UI-03 last renders", token, renders
    SmokeExpect issues, "UI-03 last Details.ScrollTop", pos, Details.ScrollTop
    SmokeExpect issues, "UI-03 last DemoPane.ScrollTop", demoPos, DemoPane.ScrollTop
    SmokeExpect issues, "UI-03 last SelectedID", "A04", SelectedID
    SmokeExpect issues, "Last visible I20 tooltip", catalog("I20")("Title")(1), Me.Controls("English" & (visibleRows - 1)).ControlTipText
    English0_Click
    previous = SelectedID
    token = renders
    LocalName0_Click
    SmokeExpect issues, "UI-04 bilingual click SelectedID", previous, SelectedID
    SmokeExpect issues, "UI-04 bilingual click renders", token, renders
    ResultsBar.Value = 0
    LanguageBox.ListIndex = 1 - LanguageBox.ListIndex
    SmokeExpect issues, "UI-04 language SelectedID", previous, SelectedID
    SmokeExpect issues, "UI-04 language firstVisible", 0, firstVisible
    SmokeExpect issues, "UI-04 language ScopeBox.ListIndex", 0, ScopeBox.ListIndex
    SmokeExpect issues, "UI-04 language SearchBox.Value", "", SearchBox.Value
    SearchBox.Value = "A04"
    SmokeExpect issues, "UI-05 short SelectedID", "A04", SelectedID
    SmokeExpect issues, "UI-05 short ResultsBar.Enabled", False, ResultsBar.Enabled
    SmokeExpect issues, "UI-05 short firstVisible", 0, firstVisible
    SearchBox.Value = ""
    testLayout = False
End Sub

Public Sub CheckCompact()
    FitLayout True
    showingDemo = False
    UpdatePanes
    lastKey = ""
    RefreshList
    Require compact And SwitchPane.Visible And Details.Visible And Not DemoPane.Visible, "Compact instructions " & Me.Width & "/" & Application.UsableWidth & "/" & compact & "/" & Details.Visible & "/" & DemoPane.Visible & "/" & SwitchPane.Visible
    SwitchPane_Click
    Require DemoPane.Visible And ExampleHeading.Visible And Not InstructionsHeading.Visible And Not Details.Visible, "Compact example"
End Sub

Public Function BoundsRecord() As String
    Dim frameItem As Object, part As Object, i As Long
    Dim other As Object
    For Each part In Me.Controls
        If part.Visible And (part.Parent Is Me) Then
            For Each other In Me.Controls
                If other.Visible And (other.Parent Is Me) And StrComp(part.Name, other.Name) < 0 Then
                    Require part.Left + part.Width <= other.Left + 1 Or other.Left + other.Width <= part.Left + 1 Or part.Top + part.Height <= other.Top + 1 Or other.Top + other.Height <= part.Top + 1, "Overlap " & part.Name & "/" & other.Name
                End If
            Next
        End If
    Next
    Require Details.SpecialEffect = 3 And DemoPane.SpecialEffect = 3, "UI-01 edging"
    For Each part In Me.Controls
        If part.Visible And (part.Parent Is Me) Then
            Require part.Left >= 0 And part.Top >= 0 And part.Left + part.Width <= Me.InsideWidth + 1 And part.Top + part.Height <= Me.InsideHeight + 1, "Root overflow " & part.Name
        End If
    Next
    BoundsRecord = SelectedID & "|" & LanguageBox.Value & "|" & Me.Width & "|" & Me.Height
    For i = 1 To 2
        If i = 1 Then Set frameItem = Details Else Set frameItem = DemoPane
        With frameItem
            BoundsRecord = BoundsRecord & vbLf & .Name & "|" & .Left & "|" & .Top & "|" & .InsideWidth & "|" & .InsideHeight & "|" & .ScrollHeight & "|" & .ScrollBars
            Require .Left >= 0 And .Left + .Width <= Me.InsideWidth + 1, "Pane width"
            For Each part In .Controls
                Require part.Top + part.Height <= .ScrollHeight + 1 And part.Left + part.Width <= .InsideWidth + 1, "Help overflow " & part.Name
                BoundsRecord = BoundsRecord & vbLf & part.Name & "|" & part.Left & "|" & part.Top & "|" & part.Width & "|" & part.Height & "|" & Len(part.Caption)
            Next
        End With
    Next
End Function

Public Sub PinValidation()
    Require Len(ValidationHome()) > 0 And SelectedID <> "", "Isolated pin test"
    PinButton_Click
End Sub
