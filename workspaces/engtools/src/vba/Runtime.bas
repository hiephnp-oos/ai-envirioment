Option Explicit
Private Declare PtrSafe Function JsCreateRuntime Lib "chakra.dll" (ByVal flags As Long, ByVal callback As LongPtr, ByRef runtimeHandle As LongPtr) As Long
Private Declare PtrSafe Function JsCreateContext Lib "chakra.dll" (ByVal runtimeHandle As LongPtr, ByRef context As LongPtr) As Long
Private Declare PtrSafe Function JsGetCurrentContext Lib "chakra.dll" (ByRef current As LongPtr) As Long
Private Declare PtrSafe Function JsAddRef Lib "chakra.dll" (ByVal handle As LongPtr, ByRef count As Long) As Long
Private Declare PtrSafe Function JsRelease Lib "chakra.dll" (ByVal handle As LongPtr, ByRef count As Long) As Long
Private Declare PtrSafe Function JsSetCurrentContext Lib "chakra.dll" (ByVal context As LongPtr) As Long
Private Declare PtrSafe Function JsRunScript Lib "chakra.dll" (ByVal script As LongPtr, ByVal cookie As LongPtr, ByVal url As LongPtr, ByRef result As LongPtr) As Long
Private Declare PtrSafe Function JsGetGlobalObject Lib "chakra.dll" (ByRef obj As LongPtr) As Long
Private Declare PtrSafe Function JsGetPropertyIdFromName Lib "chakra.dll" (ByVal prop As LongPtr, ByRef pid As LongPtr) As Long
Private Declare PtrSafe Function JsPointerToString Lib "chakra.dll" (ByVal ptr As LongPtr, ByVal size As LongPtr, ByRef result As LongPtr) As Long
Private Declare PtrSafe Function JsSetProperty Lib "chakra.dll" (ByVal obj As LongPtr, ByVal pid As LongPtr, ByVal value As LongPtr, ByVal strictMode As Long) As Long
Private Declare PtrSafe Function JsStringToPointer Lib "chakra.dll" (ByVal obj As LongPtr, ByRef ptr As LongPtr, ByRef size As LongPtr) As Long
Private Declare PtrSafe Function JsDisposeRuntime Lib "chakra.dll" (ByVal runtimeHandle As LongPtr) As Long
Private Declare PtrSafe Sub CopyBytes Lib "kernel32" Alias "RtlMoveMemory" (ByVal dst As LongPtr, ByVal src As LongPtr, ByVal size As LongPtr)
Private Declare PtrSafe Function NormalizeString Lib "normaliz.dll" (ByVal form As Long, ByVal src As LongPtr, ByVal n As Long, ByVal dst As LongPtr, ByVal capacity As Long) As Long
Private Declare PtrSafe Function LCMapStringEx Lib "kernel32" (ByVal locale As LongPtr, ByVal flags As Long, ByVal src As LongPtr, ByVal n As Long, ByVal dst As LongPtr, ByVal size As Long, ByVal reserved As LongPtr, ByVal version As LongPtr, ByVal handle As LongPtr) As Long
Private engine As LongPtr, context As LongPtr, cookie As LongPtr
Private labels As Dictionary
Private rooted As Boolean
Public Function Tr(ByVal k As String) As String
    Dim a As Variant, i As Long
    If labels Is Nothing Then
        Set labels = New Dictionary
        a = ThisWorkbook.Worksheets("_Strings").Range("A1").CurrentRegion.Value2
        For i = 1 To UBound(a)
            labels.Add CStr(a(i, 1)), CStr(a(i, 2))
        Next
    End If
    If labels.Exists(k) Then
        Tr = labels(k)
    Else
        Tr = k
        Audit "i18n", "missing", 0, 0
    End If
End Function
Public Function Asset(ByVal key As String) As String
    Dim a As Variant, i As Long
    a = ThisWorkbook.Worksheets("_Assets").Range("A1").CurrentRegion.Value2
    For i = 1 To UBound(a)
        If a(i, 1) = key Then Asset = Asset & a(i, 2)
    Next
    If Len(Asset) = 0 Then Err.Raise 5, , key
End Function
Public Sub Require(ByVal ok As Boolean, ByVal why As String)
    If Not ok Then Err.Raise vbObjectError + 701, "EngTools", why
End Sub
Private Sub CheckJs(ByVal code As Long)
    If code <> 0 Then Err.Raise vbObjectError + 702, "Chakra", Tr("Engine error ") & Hex$(code)
End Sub
Private Function ExecuteJS(ByVal script As String) As LongPtr
    Dim v As LongPtr
    cookie = cookie + 1
    CheckJs JsRunScript(StrPtr(script), cookie, StrPtr("EngTools.js"), v)
    ExecuteJS = v
End Function
Public Sub StartEngine()
    Dim dummy As String, ignored As LongPtr, req As New Dictionary
    Dim refs As Long, previous As LongPtr, script As String, rc As Long, restoreCode As Long
    JsonConverter.JsonOptions.UseDoubleForLargeNumbers = True
    dummy = Tr("EngTools")
    script = Asset("Engine") & vbLf & "var engOutput;"
    CheckJs JsGetCurrentContext(previous)
    CheckJs JsCreateRuntime(0, 0, engine)
    CheckJs JsCreateContext(engine, context)
    CheckJs JsAddRef(context, refs)
    rooted = True
    CheckJs JsSetCurrentContext(context)
    cookie = cookie + 1
    rc = JsRunScript(StrPtr(script), cookie, StrPtr("EngTools.js"), ignored)
    restoreCode = JsSetCurrentContext(previous)
    CheckJs rc
    CheckJs restoreCode
    req.Add "op", "init"
    req.Add "labels", labels
    dummy = Query(req)
End Sub
Public Sub StopEngine()
    On Error Resume Next
    Dim refs As Long, active As LongPtr
    If engine <> 0 Then
        If JsGetCurrentContext(active) = 0 Then
            If active = context Then JsSetCurrentContext 0
        End If
        If rooted Then JsRelease context, refs
        rooted = False
        JsDisposeRuntime engine
    End If
    engine = 0
    context = 0
    On Error GoTo 0
End Sub
Public Function Query(ByVal req As Dictionary) As String
    Dim text As String, obj As LongPtr, prop As LongPtr, js As LongPtr, ptr As LongPtr, size As LongPtr
    Dim previous As LongPtr, errNo As Long, msg As String, origin As String
    text = JsonConverter.ConvertToJson(req)
    Require rooted And context <> 0, Tr("Invalid settings")
    CheckJs JsGetCurrentContext(previous)
    CheckJs JsSetCurrentContext(context)
    On Error GoTo failed
    CheckJs JsGetGlobalObject(obj)
    CheckJs JsGetPropertyIdFromName(StrPtr("engInput"), prop)
    CheckJs JsPointerToString(StrPtr(text), Len(text), js)
    CheckJs JsSetProperty(obj, prop, js, 1)
    js = ExecuteJS("engOutput = bridge(engInput)")
    CheckJs JsStringToPointer(js, ptr, size)
    ' Chakra writes size_t. VBA string functions require a signed 32-bit count.
    ' Bound the UTF-16 byte length before narrowing. Keep the addresses pointer-sized.
    Dim reply As String, charCount As Long
    If size = 0 Then GoTo finished
    Require size > 0 And size <= &H3FFFFFFF And ptr <> 0, Tr("Invalid engine string length")
    charCount = CLng(size)
    reply = String$(charCount, vbNullChar)
    CopyBytes StrPtr(reply), ptr, CLngPtr(LenB(reply))
    If Left$(reply, 1) = "!" Then Err.Raise vbObjectError + 704, "EngTools", Mid$(reply, 2)
    Query = reply
finished:
    On Error GoTo 0
    CheckJs JsSetCurrentContext(previous)
    Exit Function
failed:
    errNo = Err.Number
    origin = Err.Source
    msg = Err.Description
    JsSetCurrentContext previous
    Err.Raise errNo, origin, msg
End Function
Public Function Answer(ByVal req As Dictionary) As Dictionary
    Set Answer = JsonConverter.ParseJson(Query(req))
End Function
Public Function EngineSmoke() As String
    Dim q As New Dictionary, msg As String
    On Error GoTo failed
    StartEngine
    q.Add "op", "smoke"
    EngineSmoke = Query(q)
    StopEngine
    Exit Function
failed:
    msg = Err.Description
    StopEngine
    EngineSmoke = msg
End Function
Private Function NFC(ByVal s As String) As String
    Dim n As Long, buf As String
    buf = Space$(Len(s) * 4 + 8)
    n = NormalizeString(1, StrPtr(s), Len(s), StrPtr(buf), Len(buf))
    Require n > 0, Tr("Invalid header")
    NFC = Left$(buf, n)
End Function
Public Function HeaderKey(ByVal s As String) As String
    Dim i As Long, n As Long, tmp As String, buf As String, blank As Boolean
    s = NFC(s)
    For i = 1 To Len(s)
        Select Case AscW(Mid$(s, i, 1)) And &HFFFF&
        Case 9 To 13, 32, 133, 160, 5760, 8192 To 8202, 8232, 8233, 8239, 8287, 12288
            blank = Len(tmp) > 0
        Case Else
            If blank Then tmp = tmp & " "
            tmp = tmp & Mid$(s, i, 1)
            blank = False
        End Select
    Next
    buf = Space$(Len(tmp) * 3 + 4)
    n = LCMapStringEx(StrPtr(vbNullChar), &H100, StrPtr(tmp), Len(tmp), StrPtr(buf), Len(buf), 0, 0, 0)
    Require n > 0, Tr("Invalid header")
    HeaderKey = NFC(Left$(buf, n))
End Function
