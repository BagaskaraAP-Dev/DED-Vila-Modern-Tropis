param([string]$Out)
# Tangkap jendela utama AutoCAD (jendela terlihat terbesar milik acad.exe) via PrintWindow.
Add-Type -ReferencedAssemblies System.Drawing @"
using System;
using System.Drawing;
using System.Runtime.InteropServices;
public class Cap {
  public delegate bool CB(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(CB cb, IntPtr p);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint f);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  public static string Shot(uint pid, string path) {
    SetProcessDPIAware();
    IntPtr best = IntPtr.Zero; long area = 0;
    EnumWindows((h, p) => {
      uint id; GetWindowThreadProcessId(h, out id);
      if (id == pid && IsWindowVisible(h)) {
        RECT rr; GetWindowRect(h, out rr);
        long a = (long)(rr.R - rr.L) * (rr.B - rr.T);
        if (a > area) { area = a; best = h; }
      }
      return true;
    }, IntPtr.Zero);
    if (best == IntPtr.Zero) return "no window";
    if (IsIconic(best)) { ShowWindow(best, 9); System.Threading.Thread.Sleep(800); }
    RECT r; GetWindowRect(best, out r);
    int w = r.R - r.L, ht = r.B - r.T;
    using (var bmp = new Bitmap(w, ht)) {
      using (var g = Graphics.FromImage(bmp)) {
        IntPtr hdc = g.GetHdc(); PrintWindow(best, hdc, 2); g.ReleaseHdc(hdc);
      }
      int cut = (r.L < 0 && -r.L < 20) ? -r.L : 0;
      if (w - 2 * cut < 50 || ht - 2 * cut < 50) cut = 0;
      var crop = new Rectangle(cut, cut, w - 2 * cut, ht - 2 * cut);
      using (var c = bmp.Clone(crop, bmp.PixelFormat)) {
        c.Save(path, System.Drawing.Imaging.ImageFormat.Png);
      }
      return crop.Width + "x" + crop.Height;
    }
  }
}
"@
$p = Get-Process acad | Select-Object -First 1
[Cap]::Shot([uint32]$p.Id, $Out)
