Option Explicit
Public Request As String
Private columnCount As Long
Public Sub Setup(ByVal src As Range)
    Dim c As Long, item As String, ix As Long, firstHeader As String
    Me.Caption = Tr("Live SPC")
    Hint.Caption = Tr("Select readings. Each row can be a subgroup, or split one column into consecutive groups.")
    AddressBox.Locked = True
    AddressBox.Value = src.Parent.Name & "!" & src.Address(False, False)
    AddressBox.SelStart = 0
    ChooseArea.Caption = Tr("Select")
    Headers.Caption = Tr("First row contains headers")
    Headers.Value = (VarType(src.Cells(1, 1).Value2) = vbString)
    ValuesLabel.Caption = Tr("Values")
    SizeLabel.Caption = Tr("Readings per group")
    columnCount = src.Columns.Count
    Reading.Style = 2
    Reading.Clear
    Reading.AddItem Tr("Each row is a subgroup")
    firstHeader = LCase$(Trim$(src.Cells(1, 1).Text))
    For c = 1 To src.Columns.Count
        item = src.Cells(1, c).Address(False, False)
        If Headers.Value Then item = item & "    " & Left$(src.Cells(1, c).Text, 50)
        Reading.AddItem item
        If LCase$(Trim$(src.Cells(1, c).Text)) = "measurement" Then ix = c
    Next
    If src.Columns.Count = 1 Then ix = 1
    If ix = 0 And src.Columns.Count = 2 And (firstHeader = "sequence" Or firstHeader = "stt" Or firstHeader = "date") Then ix = 2
    If ix = 0 And (src.Columns.Count > 10 Or firstHeader = "sequence" Or firstHeader = "stt") Then ix = -1
    If columnCount >= 3 And columnCount <= 11 Then
        Reading.AddItem Tr("Each row except the first column")
        If ix <= 0 Then
            Select Case firstHeader
            Case "group", "id", "subgroup", "sequence", "batch", "sample", "date", "stt"
                ix = columnCount + 1
            End Select
        End If
    End If
    Reading.ListIndex = ix
    Advanced.Caption = Tr("Advanced SPC")
    Confirm.Caption = Tr("Create chart")
    Confirm.Default = True
    Dismiss.Caption = Tr("Cancel")
    Dismiss.Cancel = True
    UpdateChoices
End Sub
Private Sub UpdateChoices()
    Dim n As Long
    GroupSize.Clear
    GroupSize.Style = 2
    If Reading.ListIndex = 0 Or Reading.ListIndex > columnCount Then
        GroupSize.AddItem Tr("Xbar-R by row")
    Else
        GroupSize.AddItem "1   /   I-MR"
        For n = 2 To 10
            GroupSize.AddItem n & "   /   Xbar-R"
        Next
    End If
    GroupSize.ListIndex = 0
End Sub
Private Sub Reading_Change()
    UpdateChoices
End Sub
Private Sub Confirm_Click()
    If Reading.ListIndex < 0 Then
        MsgBox Tr("Choose the measurement column."), vbInformation, Me.Caption
        Exit Sub
    End If
    Request = "draw"
    Me.Hide
End Sub
Private Sub ChooseArea_Click()
    Request = "pick"
    Me.Hide
End Sub
Private Sub Advanced_Click()
    Request = "advanced"
    Me.Hide
End Sub
Private Sub Dismiss_Click()
    Request = ""
    Me.Hide
End Sub
Private Sub UserForm_QueryClose(Cancel As Integer, CloseMode As Integer)
    If CloseMode = 0 Then
        Cancel = True
        Dismiss_Click
    End If
End Sub
