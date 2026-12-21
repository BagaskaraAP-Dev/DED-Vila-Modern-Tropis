Add-Type @"
using System;
using System.Runtime.InteropServices;
public class W {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
}
"@
# Windows menolak SetForegroundWindow dari proses latar; tekan-lepas Alt dulu agar diizinkan.
$p = Get-Process acad -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -like "Autodesk AutoCAD*" } | Select-Object -First 1
if (-not $p) { "jendela AutoCAD tidak ketemu"; return }
$h = $p.MainWindowHandle
for ($i = 0; $i -lt 5; $i++) {
  [W]::keybd_event(0x12, 0, 0, [UIntPtr]::Zero); [W]::keybd_event(0x12, 0, 2, [UIntPtr]::Zero)
  [W]::ShowWindow($h, 3) | Out-Null
  [W]::SetForegroundWindow($h) | Out-Null
  Start-Sleep -Milliseconds 200
  if ([W]::GetForegroundWindow() -eq $h) { break }
}
"AutoCAD di depan: $([W]::GetForegroundWindow() -eq $h)"
