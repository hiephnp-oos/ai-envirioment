param([int]$ExcelId,[int]$Handle,[string]$Expected)
$ErrorActionPreference='Stop'
. "$PSScriptRoot/legacy.ps1"
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes
$main=[Windows.Automation.AutomationElement]::FromHandle([intptr]$Handle)
if($main.Current.ProcessId -ne $ExcelId -or $main.Current.ClassName -ne 'XLMAIN'){throw 'Wrong window'}
$any=[Windows.Automation.Condition]::TrueCondition
for($i=0;$i -lt 180;$i++){
 $ds=@($main.FindAll([Windows.Automation.TreeScope]::Children,$any)|Where-Object {$_.Current.ProcessId -eq $ExcelId -and $_.Current.ClassName -eq '#32770'})
 if($ds.Count -eq 1){
  $d=$ds[0];$nodes=$d.FindAll([Windows.Automation.TreeScope]::Descendants,$any)
  $buttons=@($nodes|Where-Object {$_.Current.ClassName -eq "Button"})
  $yes=@($buttons|Where-Object {$_.Current.AutomationId -eq '6' -and $_.Current.Name.Replace('&','') -eq 'Yes'})
  $no=@($buttons|Where-Object {$_.Current.AutomationId -eq '7' -and $_.Current.Name.Replace('&','') -eq 'No'})
  $text=@($nodes|Where-Object {$_.Current.ClassName -eq "Static"}|ForEach-Object {$_.Current.Name})
  if($no.Count -ne 1){Start-Sleep -Milliseconds 150;continue}
  $ok=$yes.Count -eq 1 -and $text -ccontains $Expected -and $Expected.EndsWith(' A_01') -and $d.Current.Name -eq 'Microsoft Excel' -and $yes[0].Current.ProcessId -eq $ExcelId
  $btn=if($ok){$yes[0]}else{$no[0]}
  [AccessibleDialog]::Act([intptr]$btn.Current.NativeWindowHandle,$btn.Current.Name.Replace("&",""))
  [pscustomobject]@{pid=$ExcelId;yes=$ok;message=$text}|ConvertTo-Json -Compress
  if(!$ok){exit 2};exit 0
 }
 Start-Sleep -Milliseconds 150
}
throw 'No matching test dialog'

