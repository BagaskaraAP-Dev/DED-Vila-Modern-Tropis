param([string]$Stage)
# Bawa AutoCAD ke depan, tutup perintah aktif (PAN dll) dengan Esc, lalu jalankan skrip tahap.
& "$PSScriptRoot\show_acad.ps1" | Out-Null
Start-Sleep -Milliseconds 400
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.SendKeys]::SendWait("{ESC}")
Start-Sleep -Milliseconds 300
[System.Windows.Forms.SendKeys]::SendWait("{ESC}")
Start-Sleep -Milliseconds 500
Set-Location $PSScriptRoot
& "C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\python.exe" "$Stage.py"
