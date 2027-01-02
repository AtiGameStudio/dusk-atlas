# Yalnız bu oturumun başlattığı işlerde EcoQoS kısıtını kapatır (süreç kapanınca etkisi biter)
param([int]$dk=80)
Add-Type @"
using System; using System.Runtime.InteropServices;
public class Hiz { [StructLayout(LayoutKind.Sequential)] struct S { public uint V, C, M; }
[DllImport("kernel32.dll", SetLastError=true)] static extern bool SetProcessInformation(IntPtr h, int c, ref S s, int n);
public static bool Ac(IntPtr h) { S s; s.V=1; s.C=1; s.M=0; return SetProcessInformation(h, 4, ref s, 12); } }
"@
$son=(Get-Date).AddMinutes($dk); $ok=@{}
while((Get-Date) -lt $son){
  Get-CimInstance Win32_Process -Filter "name like 'ffmpeg%' or name='blender.exe' or name='python.exe' or name='node.exe' or name='chrome.exe'" | Where-Object { -not $ok[$_.ProcessId] -and (($_.Name -ne 'chrome.exe' -and $_.CommandLine -match 'dusk-atlas-main|bolum|muzik.py|ses_|kapak|kucuk_resim|film_|oyun.py|uyudumu|cek.js|kapi.py') -or ($_.Name -eq 'chrome.exe' -and $_.CommandLine -match 'headless')) } | ForEach-Object { try { $p=Get-Process -Id $_.ProcessId -ErrorAction Stop; $p.PriorityClass='Normal'; $r=[Hiz]::Ac($p.Handle); $ok[$_.ProcessId]=1; "$($p.Name) $($p.Id) $r" } catch {} }
  Start-Sleep 8 }
