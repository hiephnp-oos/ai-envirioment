Option Explicit
Public Accepted As Boolean
Public Result As Dictionary
Private request As Dictionary
Private opts As Dictionary
Private mainFields As Collection
Private secondary As Collection
Private columnNames As New Collection
Private pageIndex As Long
Private modeName As String
Private activeKeys(0 To 6) As String
Private inputs(0 To 6) As Object

Public Sub Setup(ByVal req As Dictionary, ByVal config As Dictionary, ByVal src As Range)
    Dim c As Long
    Set request = req
    Set opts = config("options")
    Set mainFields = config("primary")
    Set secondary = config("more")
    modeName = config("mode")
    Me.Caption = Tr(modeName)
    TitleText.Font.Size = 11
    TitleText.Font.Bold = True
    TitleText.ForeColor = RGB(19, 61, 93)
    TitleText.Caption = Tr(modeName)
    If Not src Is Nothing Then
        TitleText.Caption = Tr(modeName) & "     /     " & src.Parent.Name & "   " & src.Address(False, False)
        For c = 1 To src.Columns.Count
            If VarType(src.Cells(1, c).Value2) = vbString Then
                columnNames.Add CStr(src.Cells(1, c).Value2)
            Else
                columnNames.Add Tr("Measurement")
            End If
        Next
    End If
    GoBack.Caption = Tr("Back")
    More.Caption = Tr("More options")
    Dismiss.Caption = Tr("Cancel")
    Dismiss.Cancel = True
    Confirm.Default = True
    Confirm.Caption = Tr("Continue")
    If modeName = "pareto" Then Confirm.Caption = Tr("Create chart")
    If modeName = "spc" Or modeName = "capability" Or modeName = "dashboard" Then Confirm.Caption = Tr("Create chart")
    RenderPage
End Sub
Private Function Choices(ByVal k As String) As String
    Select Case k
    Case "type": Choices = "measurement|defectives|defects"
    Case "chart": Choices = "auto|I-MR|Xbar-R|Xbar-S|p|np|c|u"
    Case "orderType": Choices = "sequence|timestamp"
    Case "study": Choices = "ongoing|preliminary"
    Case "poolLots", "poolMachines", "files", "freeze", "rowOrder", "recursive": Choices = "yes|no"
    Case "measure", "order", "subgroup", "category", "count", "unitColumn", "part", "operator", "trial", "lot", "machine", "supplier", "product", "timestamp", "characteristicColumn", "stage", "id", "size", "tie", "variable", "value", "keys", "groups", "trim", "numeric", "dates", "values"
        If columnNames.Count > 0 Then Choices = "#"
    End Select
End Function
Private Sub RenderPage()
    Dim list As Collection, offset As Long, i As Long, bottom As Long, k As String
    Dim item As Variant, choicesText As String, pick As Object, entry As Object
    Set list = mainFields
    Hint.Caption = Tr("Select columns from the highlighted data.")
    If columnNames.Count = 0 Then Hint.Caption = Tr(modeName)
    If modeName = "spc" Then Hint.Caption = Tr("Choose the columns to plot. Leave subgroup empty for individual readings.")
    If modeName = "capability" Then Hint.Caption = Tr("Enter one or both specification limits in the same unit as the readings.")
    If modeName = "pareto" Then Hint.Caption = Tr("Leave counts empty to count occurrences of each category.")
    If pageIndex > 0 Then
        Set list = secondary
        offset = (pageIndex - 1) * 7
        Hint.Caption = Tr("More options") & "   " & pageIndex & " / " & ((secondary.Count + 6) \ 7) & "    " & Tr("For multiple columns, separate names with |.")
    End If
    bottom = 65
    For i = 0 To 6
        Set pick = Me.Controls("Pick" & i)
        Set entry = Me.Controls("Box" & i)
        entry.Visible = False
        pick.Visible = False
        Me.Controls("L" & i).Visible = False
        activeKeys(i) = ""
        If offset + i < list.Count Then
            k = list(offset + i + 1)
            activeKeys(i) = k
            Me.Controls("L" & i).Visible = True
            Me.Controls("L" & i).Caption = Tr("opt_" & k)
            choicesText = Choices(k)
            If Len(choicesText) = 0 Then
                Set inputs(i) = entry
            Else
                Set inputs(i) = pick
                pick.Clear
                pick.MatchEntry = 2
                If choicesText = "#" Then
                    pick.AddItem ""
                    If k = "order" And modeName <> "workflow" Then pick.AddItem Tr("Worksheet order")
                    For Each item In columnNames
                        pick.AddItem item
                    Next
                Else
                    For Each item In Split(choicesText, "|")
                        pick.AddItem item
                    Next
                End If
            End If
            inputs(i).Value = opts(k)
            If k = "order" And opts.Exists("rowOrder") Then
                If opts("rowOrder") = "yes" And Len(opts(k)) = 0 Then inputs(i).Value = Tr("Worksheet order")
            End If
            inputs(i).Visible = True
            bottom = bottom + 28
        End If
    Next
    GoBack.Visible = pageIndex > 0
    More.Visible = pageIndex * 7 < secondary.Count
    GoBack.Top = bottom + 8
    More.Top = bottom + 8
    If pageIndex = 0 Then More.Left = 16 Else More.Left = 68
    Confirm.Top = bottom + 8
    Dismiss.Top = bottom + 8
    Me.Height = bottom + 73
End Sub
Private Sub Remember()
    Dim i As Long, k As String, valueText As String
    For i = 0 To 6
        k = activeKeys(i)
        If Len(k) > 0 Then
            valueText = CStr(inputs(i).Value)
            If k = "order" And opts.Exists("rowOrder") Then
                If valueText = Tr("Worksheet order") Then
                    opts("rowOrder") = "yes"
                    valueText = ""
                ElseIf Len(valueText) > 0 Then
                    opts("rowOrder") = "no"
                End If
            End If
            opts(k) = valueText
        End If
    Next
End Sub
Private Sub More_Click()
    Remember
    pageIndex = pageIndex + 1
    RenderPage
End Sub
Private Sub GoBack_Click()
    Remember
    pageIndex = pageIndex - 1
    RenderPage
End Sub
Public Function Resolve() As Dictionary
    Dim k As Variant, content As String
    Remember
    For Each k In opts.Keys
        Require InStr(opts(k), vbCr) = 0 And InStr(opts(k), vbLf) = 0, Tr("Invalid settings")
        content = content & k & "=" & opts(k) & vbLf
    Next
    request("edit") = content
    Set Resolve = Answer(request)
End Function
Private Sub Confirm_Click()
    On Error GoTo failed
    Set Result = Resolve()
    If modeName = "capability" Then
        Require Len(opts("lsl")) + Len(opts("usl")) > 0, Tr("Enter one or both specification limits in the same unit as the readings.")
    End If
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
