# easy-switch-sync - Windows installer
# Usage (PowerShell):
#   irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
$ErrorActionPreference = 'Stop'
$Base = 'https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main'
$Dir  = Join-Path $env:LOCALAPPDATA 'EasySwitchSync'
$Lnk  = Join-Path ([Environment]::GetFolderPath('Startup')) 'EasySwitchSync.lnk'
$Task = 'EasySwitchSync'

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

# stop a running copy (also older versions); remove the task first so it does not restart it
if (Get-ScheduledTask -TaskName $Task -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $Task -Confirm:$false
}
Get-CimInstance Win32_Process -Filter "Name like 'python%'" |
    Where-Object { $_.CommandLine -match 'easyswitch_daemon|logi_daemon' } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force }

New-Item -ItemType Directory -Force $Dir | Out-Null
foreach ($f in 'easyswitch.py', 'easyswitch_daemon.py') {
    Invoke-WebRequest "$Base/$f" -OutFile (Join-Path $Dir $f) -UseBasicParsing
}

# Start automatically with a Task Scheduler task (no admin rights needed):
#  - at every login
#  - restarted within 1 minute if it crashes
#  - started again within 5 minutes if it was closed or killed
#    (while it runs, the extra 5-minute triggers are ignored, so this costs nothing)
if (Test-Path $Lnk) { Remove-Item $Lnk -Force }  # older versions used a Startup shortcut
$daemon = Join-Path $Dir 'easyswitch_daemon.py'
$me = "$env:USERDOMAIN\$env:USERNAME"
$action = New-ScheduledTaskAction -Execute $pyw -Argument "`"$daemon`"" -WorkingDirectory $Dir
$atLogon = New-ScheduledTaskTrigger -AtLogOn -User $me
$every5 = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 5)
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew -StartWhenAvailable `
    -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1) -Priority 5
$principal = New-ScheduledTaskPrincipal -UserId $me -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName $Task -Action $action -Trigger $atLogon, $every5 -Settings $settings `
    -Principal $principal -Description 'Easy-Switch Sync for Logitech MX: the mouse follows the keyboard.' -Force | Out-Null
Start-ScheduledTask -TaskName $Task

Write-Host ''
Write-Host 'Installed. Devices found on this computer:'
& $py (Join-Path $Dir 'easyswitch.py') list
Write-Host ''
Write-Host 'Press Easy-Switch 1/2/3 on your keyboard - the mouse now follows.'
Write-Host "Log file: $env:USERPROFILE\easy_switch_sync.log"
