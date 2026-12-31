Option Explicit
Public Accepted As Boolean
Public Kind As String
Public Seed As Long
Private Sub UserForm_Initialize()
    Me.Caption = Tr("samples")
    Hint.Caption = Tr("Choose a study. A new sheet will be added next to your current sheet.")
    Scenario.Style = 2
    Dim item As Variant
    For Each item In Split("Xbar-R / 30 x 5|I-MR / 100|Gage R&R / 10 x 3 x 3|Capability / 125|Pareto / 6|OEE / 20", "|")
        Scenario.AddItem Tr(CStr(item))
    Next
    Scenario.ListIndex = 0
    SeedLabel.Caption = Tr("Random seed")
    SeedBox.Value = CStr(1 + CLng(Timer * 1000))
    Confirm.Caption = Tr("Create sample")
    Confirm.Default = True
    Dismiss.Caption = Tr("Cancel")
    Dismiss.Cancel = True
End Sub
Private Sub Confirm_Click()
    On Error GoTo invalidSeed
    If Len(SeedBox.Value) = 0 Or SeedBox.Value Like "*[!0-9]*" Then GoTo invalidSeed
    Seed = CLng(SeedBox.Value)
    If Seed < 1 Or Seed >= 2147483647 Then GoTo invalidSeed
    Kind = Choose(Scenario.ListIndex + 1, "xr", "imr", "gage", "capability", "pareto", "oee")
    Accepted = True
    Me.Hide
    Exit Sub
invalidSeed:
    MsgBox Tr("Use an integer seed from 1 to 2147483646."), vbExclamation, Me.Caption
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
