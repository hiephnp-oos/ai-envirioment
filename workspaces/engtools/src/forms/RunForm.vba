Option Explicit
Public Accepted As Boolean
Public SecondChoice As Boolean

Private Sub UserForm_Initialize()
    Dismiss.TabIndex = 0
    Alternate.Visible = False
    ModeChoice.Visible = False
    UniqueValues.Visible = False
    PreviewList.Visible = False
End Sub

Private Sub Alternate_Click()
    SecondChoice = True
    Me.Hide
End Sub
Private Sub Confirm_Click()
    Accepted = True
    Me.Hide
End Sub
Private Sub Dismiss_Click()
    Me.Hide
End Sub
Private Sub UserForm_QueryClose(Cancel As Integer, CloseMode As Integer)
    If CloseMode = 0 Then
        Cancel = True
        Me.Hide
    End If
End Sub

Private Sub ModeChoice_Change()
    If Not ModeChoice.Visible Then Exit Sub
    UniqueValues.Value = False
    UniqueValues.Enabled = InStr("|integer|decimal|ranges|discrete|date|time|", "|" & ModeChoice.Value & "|") > 0
    Select Case ModeChoice.Value
    Case "integer": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""integer""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""min"": 1," & vbCrLf & " ""max"": 100," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "decimal": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""decimal""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""min"": -1," & vbCrLf & " ""max"": 1," & vbCrLf & " ""precision"": 2," & vbCrLf & " ""step"": 0.05," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "normal": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""normal""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""mean"": 0," & vbCrLf & " ""sd"": 1," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "truncated": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""truncated""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""mean"": 0," & vbCrLf & " ""sd"": 1," & vbCrLf & " ""min"": -2," & vbCrLf & " ""max"": 2," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "ranges": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""ranges""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""ranges"": [" & vbCrLf & "  [" & vbCrLf & "   1," & vbCrLf & "   3," & vbCrLf & "   1" & vbCrLf & "  ]," & vbCrLf & "  [" & vbCrLf & "   5," & vbCrLf & "   9," & vbCrLf & "   2" & vbCrLf & "  ]" & vbCrLf & " ]," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "discrete": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""discrete""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""values"": [" & vbCrLf & "  [" & vbCrLf & "   ""A""," & vbCrLf & "   2" & vbCrLf & "  ]," & vbCrLf & "  [" & vbCrLf & "   ""B""," & vbCrLf & "   1" & vbCrLf & "  ]" & vbCrLf & " ]," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "date": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""date""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""min"": ""2026-01-01""," & vbCrLf & " ""max"": ""2026-01-31""," & vbCrLf & " ""step"": 1," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "time": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""time""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""min"": 0," & vbCrLf & " ""max"": 82800," & vbCrLf & " ""step"": 3600," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "text": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""text""," & vbCrLf & " ""seed"": 12345," & vbCrLf & " ""charset"": ""alnum""," & vbCrLf & " ""length"": 6," & vbCrLf & " ""count"": 10" & vbCrLf & "}"
    Case "shuffle": OptionsBox.Value = "{" & vbCrLf & " ""mode"": ""shuffle""," & vbCrLf & " ""seed"": 12345" & vbCrLf & "}"
    End Select
End Sub
