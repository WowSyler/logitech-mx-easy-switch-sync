# easy-switch-sync - Windows installer
# Usage (PowerShell):
#   irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
$ErrorActionPreference = 'Stop'
$Base = 'https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main'
$Dir  = Join-Path $env:LOCALAPPDATA 'EasySwitchSync'
$Lnk  = Join-Path ([Environment]::GetFolderPath('Startup')) 'EasySwitchSync.lnk'

function Get-Python {
    foreach ($c in 'python', 'py') {
        if (Get-Command $c -ErrorAction SilentlyContinue) {
            $exe = & $c -c 'import sys; print(sys.executable)' 2>$null
            if ($LASTEXITCODE -eq 0 -and $exe) { return $exe.Trim() }
        }
    }
    return $null
}

$py = Get-Python
if (-not $py) {
    Write-Host 'Python not found, installing with winget...'
    winget install -e --id Python.Python.3.13 --accept-package-agreements --accept-source-agreements
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'User') + ';' + [Environment]::GetEnvironmentVariable('Path', 'Machine')
    $py = Get-Python
    if (-not $py) { throw 'Python installation failed. Install Python 3 from python.org and run again.' }
}
$pyw = Join-Path (Split-Path $py) 'pythonw.exe'
& $py -m pip install --user --quiet --disable-pip-version-check --upgrade hidapi

# stop a running copy (also older versions)
Get-CimInstance Win32_Process -Filter "Name like 'python%'" |
    Where-Object { $_.CommandLine -match 'easyswitch_daemon|logi_daemon' } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force }

New-Item -ItemType Directory -Force $Dir | Out-Null
foreach ($f in 'easyswitch.py', 'easyswitch_daemon.py') {
    Invoke-WebRequest "$Base/$f" -OutFile (Join-Path $Dir $f) -UseBasicParsing
}

# start with Windows
$daemon = Join-Path $Dir 'easyswitch_daemon.py'
$sh = (New-Object -ComObject WScript.Shell).CreateShortcut($Lnk)
$sh.TargetPath = $pyw
$sh.Arguments = "`"$daemon`""
$sh.WorkingDirectory = $Dir
$sh.Save()
Start-Process $pyw -ArgumentList "`"$daemon`"" -WorkingDirectory $Dir

Write-Host ''
Write-Host 'Installed. Devices found on this computer:'
& $py (Join-Path $Dir 'easyswitch.py') list
Write-Host ''
Write-Host 'Press Easy-Switch 1/2/3 on your keyboard - the mouse now follows.'
Write-Host "Log file: $env:USERPROFILE\easy_switch_sync.log"
