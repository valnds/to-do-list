$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$appName = "VovchikTodo"
$distDir = Join-Path $projectRoot "dist"
$buildDir = Join-Path $projectRoot "build"
$payloadDir = Join-Path $buildDir "installer_payload"
$installerExe = Join-Path $distDir "$appName-Setup.exe"
$sedPath = Join-Path $buildDir "$appName-Setup.sed"

$pyinstaller = (Get-Command pyinstaller.exe -ErrorAction Stop).Source
$iexpress = (Get-Command iexpress.exe -ErrorAction Stop).Source

Remove-Item -LiteralPath $distDir -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item -LiteralPath $buildDir -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Path $distDir -Force | Out-Null
New-Item -ItemType Directory -Path $payloadDir -Force | Out-Null

& $pyinstaller `
    --noconfirm `
    --clean `
    --windowed `
    --onefile `
    --name $appName `
    --collect-all customtkinter `
    --distpath $distDir `
    --workpath (Join-Path $buildDir "pyinstaller") `
    --specpath $buildDir `
    (Join-Path $projectRoot "main.py")

if ($LASTEXITCODE -ne 0) {
    throw "PyInstaller failed with exit code $LASTEXITCODE"
}

$builtExe = Join-Path $distDir "$appName.exe"
if (-not (Test-Path -LiteralPath $builtExe)) {
    throw "Built executable was not found: $builtExe"
}

Copy-Item -LiteralPath $builtExe -Destination (Join-Path $payloadDir "$appName.exe") -Force
Copy-Item -LiteralPath (Join-Path $projectRoot "installer\install.ps1") -Destination (Join-Path $payloadDir "install.ps1") -Force
Copy-Item -LiteralPath (Join-Path $projectRoot "installer\uninstall.ps1") -Destination (Join-Path $payloadDir "uninstall.ps1") -Force

$payloadDirForSed = $payloadDir.TrimEnd("\") + "\"
$targetForSed = $installerExe
$sed = @"
[Version]
Class=IEXPRESS
SEDVersion=3

[Options]
PackagePurpose=InstallApp
ShowInstallProgramWindow=1
HideExtractAnimation=1
UseLongFileName=1
InsideCompressed=0
CAB_FixedSize=0
CAB_ResvCodeSigning=0
RebootMode=N
InstallPrompt=%InstallPrompt%
DisplayLicense=%DisplayLicense%
FinishMessage=%FinishMessage%
TargetName=%TargetName%
FriendlyName=%FriendlyName%
AppLaunched=%AppLaunched%
PostInstallCmd=%PostInstallCmd%
AdminQuietInstCmd=%AdminQuietInstCmd%
UserQuietInstCmd=%UserQuietInstCmd%
SourceFiles=SourceFiles

[Strings]
InstallPrompt=
DisplayLicense=
FinishMessage=Vovchik Todo installed. Task database was cleared.
TargetName=$targetForSed
FriendlyName=Vovchik Todo Setup
AppLaunched=powershell.exe -NoProfile -ExecutionPolicy Bypass -File install.ps1
PostInstallCmd=<None>
AdminQuietInstCmd=
UserQuietInstCmd=
FILE0="$appName.exe"
FILE1="install.ps1"
FILE2="uninstall.ps1"

[SourceFiles]
SourceFiles0=$payloadDirForSed

[SourceFiles0]
%FILE0%=
%FILE1%=
%FILE2%=
"@

$ascii = [System.Text.Encoding]::ASCII
[System.IO.File]::WriteAllText($sedPath, $sed, $ascii)

& $iexpress /N /Q $sedPath
if ($LASTEXITCODE -ne 0) {
    throw "IExpress failed with exit code $LASTEXITCODE"
}

$deadline = (Get-Date).AddSeconds(180)
while (-not (Test-Path -LiteralPath $installerExe) -and (Get-Date) -lt $deadline) {
    Start-Sleep -Milliseconds 500
}

if (-not (Test-Path -LiteralPath $installerExe)) {
    throw "Installer was not found: $installerExe"
}

Write-Host "Executable: $builtExe"
Write-Host "Installer:  $installerExe"
