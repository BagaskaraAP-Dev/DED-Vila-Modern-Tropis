# Potong ribbon & status bar dari screenshot lembar master (final.png) untuk laporan Word.
# Gambar per zona dibuat oleh capture_sheets.py.
Add-Type -AssemblyName System.Drawing
$src = "C:\Users\User\Desktop\DED-Vila-AutoCAD\screenshots"
$dst = "$src\laporan"
New-Item -ItemType Directory -Force $dst | Out-Null
$names = "final"
foreach ($n in $names) {
  $img = [System.Drawing.Image]::FromFile("$src\$n.png")
  $rect = New-Object System.Drawing.Rectangle 0, 258, 1866, 838
  $bmp = New-Object System.Drawing.Bitmap $img
  $c = $bmp.Clone($rect, $bmp.PixelFormat)
  $c.Save("$dst\$n.png", [System.Drawing.Imaging.ImageFormat]::Png)
  $c.Dispose(); $bmp.Dispose(); $img.Dispose()
  "$n ok"
}
