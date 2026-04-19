$ErrorActionPreference = "Stop"

$appName = "VovchikTodo"
$exeName = "$appName.exe"
$installDir = Join-Path $env:LOCALAPPDATA $appName
$dataDir = Join-Path $env:APPDATA $appName
$startMenuDir = Join-Path ([Environment]::GetFolderPath("StartMenu")) "Programs\$appName"
$desktopDir = [Environment]::GetFolderPath("Desktop")
$targetExe = Join-Path $installDir $exeName
$uninstallScript = Join-Path $installDir "uninstall.ps1"

function New-AppShortcut {
    param(
        [Parameter(Mandatory = $true)]
        [string] $Path,
        [Parameter(Mandatory = $true)]
        [string] $TargetPath,
        [string] $WorkingDirectory = "",
        [string] $IconLocation = ""
    )

    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut($Path)
    $shortcut.TargetPath = $TargetPath
    if ($WorkingDirectory) {
        $shortcut.WorkingDirectory = $WorkingDirectory
    }
    if ($IconLocation) {
        $shortcut.IconLocation = $IconLocation
    }
    $shortcut.Save()
}

New-Item -ItemType Directory -Path $installDir -Force | Out-Null
New-Item -ItemType Directory -Path $dataDir -Force | Out-Null
New-Item -ItemType Directory -Path $startMenuDir -Force | Out-Null

Copy-Item -LiteralPath (Join-Path $PSScriptRoot $exeName) -Destination $targetExe -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot "uninstall.ps1") -Destination $uninstallScript -Force

$emptyData = @{
    theme = "Dark"
    tasks = @()
} | ConvertTo-Json -Depth 4
$dataFile = Join-Path $dataDir "tasks.json"
$utf8NoBom = [System.Text.UTF8Encoding]::new($false)
[System.IO.File]::WriteAllText($dataFile, $emptyData + [Environment]::NewLine, $utf8NoBom)

New-AppShortcut `
    -Path (Join-Path $startMenuDir "$appName.lnk") `
    -TargetPath $targetExe `
    -WorkingDirectory $installDir `
    -IconLocation $targetExe

New-AppShortcut `
    -Path (Join-Path $desktopDir "$appName.lnk") `
    -TargetPath $targetExe `
    -WorkingDirectory $installDir `
    -IconLocation $targetExe

$uninstallShortcut = Join-Path $startMenuDir "Uninstall $appName.lnk"
New-AppShortcut `
    -Path $uninstallShortcut `
    -TargetPath "powershell.exe" `
    -WorkingDirectory $installDir `
    -IconLocation $targetExe

$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($uninstallShortcut)
$shortcut.TargetPath = "powershell.exe"
$shortcut.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$uninstallScript`""
$shortcut.WorkingDirectory = $installDir
$shortcut.IconLocation = $targetExe
$shortcut.Save()

$uninstallKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\$appName"
New-Item -Path $uninstallKey -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "DisplayName" -Value "Vovchik Todo" -PropertyType String -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "DisplayVersion" -Value "1.0.0" -PropertyType String -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "Publisher" -Value "Vovchik" -PropertyType String -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "InstallLocation" -Value $installDir -PropertyType String -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "DisplayIcon" -Value $targetExe -PropertyType String -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "UninstallString" -Value "powershell.exe -NoProfile -ExecutionPolicy Bypass -File `"$uninstallScript`"" -PropertyType String -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "NoModify" -Value 1 -PropertyType DWord -Force | Out-Null
New-ItemProperty -Path $uninstallKey -Name "NoRepair" -Value 1 -PropertyType DWord -Force | Out-Null

Write-Host "Vovchik Todo installed to $installDir"
Write-Host "Task database cleared at $dataFile"
