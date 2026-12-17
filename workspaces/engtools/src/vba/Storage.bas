Option Explicit
Private Declare PtrSafe Function MoveFileExW Lib "kernel32" (ByVal src As LongPtr, ByVal dest As LongPtr, ByVal flags As Long) As Long
Public RunID As String
Public Function FS() As Object
    Set FS = CreateObject("Scripting.FileSystemObject")
End Function
Public Function Home(ByVal folder As String) As String
    Dim baseFolder As String
    baseFolder = Environ$("LOCALAPPDATA")
    Require Len(baseFolder) > 2, Tr("Local application data unavailable")
    baseFolder = baseFolder & "\EngTools"
    If Not FS.FolderExists(baseFolder) Then FS.CreateFolder baseFolder
    Home = baseFolder & "\" & folder
    If Not FS.FolderExists(Home) Then FS.CreateFolder Home
    Home = Home & "\"
End Function
Public Function Stream(ByVal kind As Long) As Object
    Set Stream = CreateObject("ADODB.Stream")
    Stream.Type = kind
    If kind = 2 Then Stream.Charset = "utf-8"
    Stream.Open
End Function
Public Function ReadText(ByVal path As String) As String
    Dim a As Object
    Set a = Stream(2)
    a.LoadFromFile path
    ReadText = a.ReadText
    a.Close
    If Left$(ReadText, 1) = ChrW(&HFEFF) Then ReadText = Mid$(ReadText, 2)
End Function
Public Sub WriteText(ByVal path As String, ByVal s As String, Optional ByVal bom As Boolean, Optional ByVal append As Boolean)
    Dim a As Object, b As Object
    Set a = Stream(2)
    a.WriteText s
    a.Position = 0
    a.Type = 1
    If Not bom Then a.Position = 3
    Set b = Stream(1)
    If append And FS.FileExists(path) Then
        b.LoadFromFile path
        b.Position = b.Size
    End If
    a.CopyTo b
    b.SaveToFile path, IIf(append, 2, 1)
    b.Close
    a.Close
End Sub
Public Sub Audit(ByVal moduleName As String, ByVal stepName As String, ByVal code As Long, ByVal count As Long)
    Dim d As New Dictionary
    On Error GoTo failed
    d.Add "timestamp", Format$(Now, "yyyy-mm-dd\Thh:nn:ss")
    d.Add "run", RunID
    d.Add "version", "1.0"
    d.Add "module", moduleName
    d.Add "step", stepName
    d.Add "error", code
    d.Add "count", count
    WriteText Home("Logs") & "EngTools-" & Format$(Date, "yyyymmdd") & ".jsonl", JsonConverter.ConvertToJson(d) & vbLf, False, True
    Exit Sub
failed:
    MsgBox Tr("Could not write diagnostic log."), vbExclamation
End Sub
Public Function PresetPath(ByVal label As String) As String
    Dim i As Long
    Require Len(label) > 0 And Len(label) <= 48, Tr("Use 1 to 48 letters, digits, spaces or hyphens.")
    For i = 1 To Len(label)
        Require Mid$(label, i, 1) Like "[A-Za-z0-9_ -]", Tr("Invalid preset name")
    Next
    PresetPath = Home("Presets") & "P_" & label & ".json"
End Function
Public Function ValidPreset(ByVal s As String) As Dictionary
    Dim q As New Dictionary
    q.Add "op", "preset"
    q.Add "text", s
    Set ValidPreset = Answer(q)
End Function
Public Sub SaveConfig(ByVal label As String, ByVal config As Dictionary)
    Dim path As String, tmp As String, d As New Dictionary, test As Dictionary, s As String, flags As Long
    path = PresetPath(label)
    If FS.FileExists(path) Then
        Set test = ValidPreset(ReadText(path))
        If MsgBox(Tr("Replace preset? ") & label, vbYesNo) <> vbYes Then Exit Sub
        flags = 1
    End If
    d.Add "version", 2
    d.Add "name", label
    d.Add "mode", config("mode")
    d.Add "options", config("options")
    s = JsonConverter.ConvertToJson(d)
    Set test = ValidPreset(s)
    tmp = Home("Presets") & FS.GetTempName
    WriteText tmp, s
    Require ReadText(tmp) = s, Tr("Preset verification failed")
    Require MoveFileExW(StrPtr(tmp), StrPtr(path), flags Or 8) <> 0, Tr("Preset save failed")
    Require ReadText(path) = s, Tr("Preset verification failed")
    If label = "_defaults" Then MsgBox Tr("Settings saved"), vbInformation, Tr("EngTools")
End Sub
Public Function PickFolder() As String
    With Application.FileDialog(msoFileDialogFolderPicker)
        If .Show <> -1 Then Err.Raise 18
        PickFolder = .SelectedItems(1)
    End With
End Function
Public Function FreeFileName(ByVal folder As String, ByVal stem As String, ByVal ext As String) As String
    Dim ch As Variant, suffix As String, n As Long
    For Each ch In Array("\", "/", ":", "*", "?", """", "<", ">", "|", vbCr, vbLf, vbTab)
        stem = Replace(stem, ch, "_")
    Next
    stem = Left$(Trim$(stem), 90)
    If Len(stem) = 0 Or UCase$(stem) Like "COM#" Or UCase$(stem) Like "LPT#" Or InStr("|CON|PRN|NUL|AUX|", "|" & UCase$(stem) & "|") Then stem = "_" & stem
    Do
        FreeFileName = FS.BuildPath(folder, stem & suffix & ext)
        If Not FS.FileExists(FreeFileName) Then Exit Do
        n = n + 1
        suffix = "_" & n
    Loop
    If n Then Audit "files", "collision", 0, n
End Function
Public Function BaseNode() As Object
    Set BaseNode = CreateObject("MSXML2.DOMDocument.6.0").createElement("data")
    BaseNode.DataType = "bin.base64"
End Function
Public Sub OpenTemplate(ByVal code As String, ByVal src As Range)
    Dim node As Object, a As Object, path As String, w As Workbook, area As Range
    Set node = BaseNode()
    node.Text = Asset(code)
    Set a = Stream(1)
    a.Write node.nodeTypedValue
    path = Home("Scratch") & FS.GetTempName & ".xlsx"
    a.SaveToFile path, 1
    a.Close
    Set w = Application.Workbooks.Add(path)
    FS.DeleteFile path
    If code = "T16" And Not src Is Nothing Then
        If MsgBox(Tr("Prefill from selected Control Plan columns Characteristic through Plus, without headers?"), vbYesNo) = vbYes Then
            Require src.Columns.Count = 5 And src.Rows.Count <= 100, Tr("Select five columns and up to 100 rows.")
            Set area = w.Worksheets("Inspection").Range("A6").Resize(src.Rows.Count, 5)
            area.Columns(1).NumberFormat = "@"
            area.Columns(2).NumberFormat = "@"
            Dim row As Long, col As Long, values As Variant
            values = src.Value2
            For row = 1 To UBound(values)
                For col = 3 To 5
                    Require VarType(values(row, col)) = vbDouble Or IsEmpty(values(row, col)), Tr("Select numeric specifications.")
                Next
            Next
            area.Value2 = values
        End If
    End If
End Sub
