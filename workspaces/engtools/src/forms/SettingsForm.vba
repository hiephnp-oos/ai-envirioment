Option Explicit
Public Accepted As Boolean
Private fields As Variant
Private Sub UserForm_Initialize()
    Me.Caption = Tr("settings")
    fields = Split("decimal thousands rules limit cpk ppk confidence alpha good conditional ndc bars parts operators trials", " ")
    SectionA.Caption = Tr("Analysis defaults")
    SectionB.Caption = Tr("Study design and limits")
    SectionA.Font.Bold = True
    SectionB.Font.Bold = True
    SectionA.ForeColor = RGB(0, 100, 92)
    SectionB.ForeColor = SectionA.ForeColor
    Hint.Caption = Tr("Use a dot for thresholds. Decimal mark applies to imported measurements.")
    Confirm.Caption = Tr("Save settings")
    Dismiss.Caption = Tr("Cancel")
    ResetFields.Caption = Tr("Reset fields")
    Confirm.Default = True
    Dismiss.Cancel = True
    inp_decimal.Style = 2
    inp_decimal.AddItem "."
    inp_decimal.AddItem ","
    inp_thousands.Style = 2
    inp_thousands.AddItem "no"
    inp_thousands.AddItem "yes"
End Sub
Public Sub Populate(ByVal opts As Dictionary)
    Dim field As Variant
    For Each field In fields
        Me.Controls("lbl_" & field).Caption = Tr("opt_" & field)
        Me.Controls("inp_" & field).Value = CStr(opts(field))
    Next
End Sub
Public Function EditText() As String
    Dim field As Variant
    For Each field In fields
        EditText = EditText & field & "=" & Trim$(CStr(Me.Controls("inp_" & field).Value)) & vbLf
    Next
End Function
Private Sub ResetFields_Click()
    Dim q As New Dictionary, reply As Dictionary
    On Error GoTo failed
    q.Add "op", "config"
    q.Add "mode", "settings"
    Set reply = Answer(q)
    Populate reply("options")
    Exit Sub
failed:
    MsgBox Err.Description, vbExclamation, Me.Caption
End Sub
Private Sub Confirm_Click()
    Dim q As New Dictionary, reply As Dictionary
    On Error GoTo failed
    q.Add "op", "config"
    q.Add "mode", "settings"
    q.Add "nativeForm", True
    q.Add "edit", EditText()
    Set reply = Answer(q)
    Accepted = True
    Me.Hide
    Exit Sub
failed:
    MsgBox Err.Description, vbExclamation, Me.Caption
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
