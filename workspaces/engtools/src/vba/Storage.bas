Option Explicit
Private Declare PtrSafe Function MoveFileExW Lib "kernel32" (ByVal src As LongPtr, ByVal dest As LongPtr, ByVal flags As Long) As Long
Public RunID As String
Private completedFiles As Long, plannedFiles As Long, exportFolder As String

Public Sub ResetExports()
    completedFiles = 0
    plannedFiles = 0
    exportFolder = ""
End Sub

Public Sub PlanExports(ByVal count As Long, ByVal folder As String)
    plannedFiles = count
    exportFolder = folder
    If Right$(exportFolder, 1) = "\" And Len(exportFolder) > 3 Then exportFolder = Left$(exportFolder, Len(exportFolder) - 1)
End Sub

Public Function ExportNote(ByVal code As Long) As String
    Dim msg As String, failedCount As Long
    If plannedFiles = 0 Then Exit Function
    If code <> 0 And completedFiles < plannedFiles Then failedCount = 1
    If code = 0 And completedFiles < plannedFiles Then Exit Function
    msg = Replace(Tr("output.files"), "{ok}", CStr(completedFiles))
    msg = Replace(msg, "{failed}", CStr(failedCount))
    msg = Replace(msg, "{skipped}", CStr(plannedFiles - completedFiles - failedCount))
    ExportNote = vbCrLf & msg & vbCrLf & Replace(Tr("output.destination"), "{folder}", FS.GetFileName(exportFolder))
End Function
Public Function FS() As Object
    Set FS = CreateObject("Scripting.FileSystemObject")
End Function
Public Function Home(ByVal folder As String) As String
    Dim baseFolder As String
    baseFolder = Environ$("LOCALAPPDATA")
    ' Called before Ribbon translations exist. VBA evaluates even unused error arguments.
    Require Len(baseFolder) > 2, CachedLabel("Local application data unavailable")
    baseFolder = baseFolder & "\EngTools"
    If Len(ValidationHome()) > 0 Then baseFolder = ValidationHome()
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
    MsgBox CachedLabel("Could not write diagnostic log.") & " " & Err.Description, vbExclamation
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
    If Len(ValidationHome()) > 0 Then
        PickFolder = Home("Output")
        Exit Function
    End If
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
Public Sub SavePreference(ByVal key As String, ByVal text As String)
    Dim path As String, tmp As String
    path = Home("Preferences") & key & ".txt"
    tmp = Home("Preferences") & FS.GetTempName
    WriteText tmp, text
    Require ReadText(tmp) = text, Tr("Preset verification failed")
    Require MoveFileExW(StrPtr(tmp), StrPtr(path), 9) <> 0, Tr("Preset save failed")
End Sub

Public Function Preference(ByVal key As String) As String
    Dim path As String
    path = Home("Preferences") & key & ".txt"
    If FS.FileExists(path) Then Preference = ReadText(path)
End Function

Public Sub RememberTool(ByVal id As String)
    Dim item As Variant, recent As String, count As Long
    On Error GoTo unavailable
    recent = "|" & id & "|"
    For Each item In Split(Preference("Recent"), "|")
        If item Like "[A-I]##" And item <> id And count < 9 Then
            recent = recent & item & "|"
            count = count + 1
        End If
    Next
    SavePreference "Recent", recent
    Exit Sub
unavailable:
    Audit "Recent", "save", Err.Number, 0
End Sub

Public Sub SettingsTransfer()
    Dim path As String, choice As Long, config As Dictionary, selectedFile As Variant
    choice = MsgBox(Tr("Export or import"), vbYesNoCancel, Tr("settings"))
    If choice = vbYes Then
        path = PresetPath("_defaults")
        Set config = ValidPreset(ReadText(path))
        Require config("mode") = "settings", Tr("Invalid settings")
        WriteText FreeFileName(PickFolder(), "EngTools-settings", ".json"), ReadText(path)
    ElseIf choice = vbNo Then
        selectedFile = Application.GetOpenFilename("JSON (*.json),*.json")
        If VarType(selectedFile) = vbBoolean Then Exit Sub
        Require FS.GetFile(selectedFile).Size < 65536, Tr("Invalid settings")
        Set config = ValidPreset(ReadText(CStr(selectedFile)))
        Require config("mode") = "settings", Tr("Invalid settings")
        SaveConfig "_defaults", config
    End If
End Sub

' The new directory is owned only after CreateFolder succeeds. Never replace the destination.
Private Function NewStage(ByVal destination As String) As String
    Dim folder As Object
    Set folder = FS.CreateFolder(FS.BuildPath(FS.GetParentFolderName(destination), FS.GetTempName))
    NewStage = FS.BuildPath(folder.Path, "output." & FS.GetExtensionName(destination))
End Function

Private Sub DiscardStage(ByVal stage As String)
    If Len(stage) = 0 Then Exit Sub
    On Error Resume Next
    If FS.FileExists(stage) Then FS.DeleteFile stage
    RmDir FS.GetParentFolderName(stage)
    On Error GoTo 0
End Sub

Private Sub PublishStage(ByVal stage As String, ByVal destination As String)
    Require FS.GetFile(stage).Size > 0, "Empty export"
    Require MoveFileExW(StrPtr(stage), StrPtr(destination), 8) <> 0, "Export destination exists, locked or unavailable"
    completedFiles = completedFiles + 1
    DiscardStage stage
End Sub

Public Sub SavePdf(ByVal source As Object, ByVal destination As String)
    Dim stage As String, code As Long, reason As String
    On Error GoTo failed
    stage = NewStage(destination)
    source.ExportAsFixedFormat xlTypePDF, stage
    PublishStage stage, destination
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    DiscardStage stage
    Err.Raise code, "SavePdf", reason
End Sub

Public Sub SaveGenerated(ByRef book As Workbook, ByVal destination As String, ByVal minRows As Long, Optional ByVal charts As Long = -1)
    Dim stage As String, code As Long, reason As String, prior As Long, restore As Boolean
    On Error GoTo failed
    Dim snapshot() As Byte, guardFile As Integer, held As Boolean
    stage = NewStage(destination)
    Require Not book.HasVBProject And IsEmpty(book.LinkSources(xlExcelLinks)) And IsEmpty(book.LinkSources(xlOLELinks)) And book.Connections.Count = 0 And book.Sheets.Count = book.Worksheets.Count, "Unsafe export"
    Require book.Names.Count = 0, "Unexpected export names before save: expected=0 actual=" & CStr(book.Names.Count)
    book.SaveAs stage, xlOpenXMLWorkbook
    guardFile = FreeFile
    Open stage For Binary Access Read Shared As #guardFile
    held = True
    Require LOF(guardFile) > 0, "Empty stage"
    ReDim snapshot(0 To LOF(guardFile) - 1)
    Get #guardFile, 1, snapshot
    Close #guardFile
    held = False
    book.Close False
    Set book = Nothing
    guardFile = FreeFile
    Open stage For Binary Access Read Lock Write As #guardFile
    held = True
    Require LOF(guardFile) = UBound(snapshot) + 1, "Export changed"
    Dim block() As Byte, pos As Long, i As Long, count As Long
    Do While pos <= UBound(snapshot)
        count = UBound(snapshot) - pos + 1
        If count > 65536 Then count = 65536
        ReDim block(0 To count - 1)
        Get #guardFile, pos + 1, block
        For i = 0 To count - 1
            If block(i) <> snapshot(pos + i) Then Err.Raise 5, , "Export changed"
        Next
        pos = pos + count
    Loop
    Erase snapshot
    prior = Application.AutomationSecurity
    restore = True
    Application.AutomationSecurity = msoAutomationSecurityForceDisable
    Set book = Application.Workbooks.Open(stage, UpdateLinks:=0, ReadOnly:=True, AddToMru:=False)
    Application.AutomationSecurity = prior
    restore = False
    Require book.Sheets.Count = book.Worksheets.Count And IsEmpty(book.LinkSources(xlOLELinks)), "Unsafe sheets"
    Require book.Names.Count = 0, "Unexpected export names after reopen: expected=0 actual=" & CStr(book.Names.Count)
    Require book.ReadOnly And book.FileFormat = xlOpenXMLWorkbook And Not book.HasVBProject, "Invalid export"
    Require IsEmpty(book.LinkSources(xlExcelLinks)) And book.Connections.Count = 0, "Linked export"
    Require book.Worksheets(1).UsedRange.Rows.Count >= minRows, "Incomplete export"
    Require book.Worksheets(1).UsedRange.HasFormula = False, "Unexpected formula"
    If charts >= 0 Then Require book.Worksheets(1).Shapes.Count = charts, "Missing chart"
    book.Close False
    Set book = Nothing
    Close #guardFile
    held = False
    PublishStage stage, destination
    Exit Sub
failed:
    code = Err.Number
    reason = Err.Description
    On Error Resume Next
    If held Then Close #guardFile
    If restore Then Application.AutomationSecurity = prior
    If Not book Is Nothing Then book.Close False
    Set book = Nothing
    DiscardStage stage
    On Error GoTo 0
    Err.Raise code, "SaveGenerated", reason
End Sub

Public Sub CountCsvExport()
    completedFiles = completedFiles + 1
End Sub
