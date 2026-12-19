Option Explicit
Public Accepted As Boolean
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
