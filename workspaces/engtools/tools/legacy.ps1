Add-Type -ReferencedAssemblies Accessibility -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
using Accessibility;
public static class AccessibleDialog {
[DllImport("oleacc.dll")] static extern int AccessibleObjectFromWindow(IntPtr hwnd,uint obj,ref Guid id,[MarshalAs(UnmanagedType.Interface)]out IAccessible control);
public static void Act(IntPtr hwnd,string label){
 var id=typeof(IAccessible).GUID;IAccessible c;
 if(AccessibleObjectFromWindow(hwnd,0xfffffffc,ref id,out c)!=0 || c.get_accName(0).Replace("&","")!=label || (int)c.get_accRole(0)!=43)throw new Exception("button mismatch");
 c.accDoDefaultAction(0);
}
}
"@
