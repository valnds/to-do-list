$ErrorActionPreference = "SilentlyContinue"

$appName = "VovchikTodo"
$installDir = Join-Path $env:LOCALAPPDATA $appName
$startMenuDir = Join-Path ([Environment]::GetFolderPath("StartMenu")) "Programs\$appName"
$desktopShortcut = Join-Path ([Environment]::GetFolderPath("Desktop")) "$appName.lnk"
$uninstallKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\$appName"

Get-Process -Name $appName | Stop-Process -Force

Remove-Item -LiteralPath $desktopShortcut -Force
Remove-Item -LiteralPath $startMenuDir -Recurse -Force
Remove-Item -LiteralPath $uninstallKey -Recurse -Force

$currentScript = $MyInvocation.MyCommand.Path
$cleanupScript = Join-Path $env:TEMP "$appName-cleanup.ps1"
@"
Start-Sleep -Seconds 1
Remove-Item -LiteralPath "$installDir" -Recurse -Force
Remove-Item -LiteralPath "$cleanupScript" -Force
"@ | Set-Content -LiteralPath $cleanupScript -Encoding ASCII

Start-Process -FilePath "powershell.exe" -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$cleanupScript`"" -WindowStyle Hidden
