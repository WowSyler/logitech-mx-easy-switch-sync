# easy-switch-sync - Windows uninstaller
# Usage (PowerShell):
#   irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_windows.ps1 | iex
if (Get-ScheduledTask -TaskName 'EasySwitchSync' -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName 'EasySwitchSync' -Confirm:$false
}
Get-CimInstance Win32_Process -Filter "Name like 'python%'" |
    Where-Object { $_.CommandLine -match 'easyswitch_daemon' } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Remove-Item (Join-Path ([Environment]::GetFolderPath('Startup')) 'EasySwitchSync.lnk') -ErrorAction SilentlyContinue
Remove-Item (Join-Path $env:LOCALAPPDATA 'EasySwitchSync') -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "$env:USERPROFILE\easy_switch_sync.log" -ErrorAction SilentlyContinue
Write-Host 'easy-switch-sync removed. Easy-Switch keys work as before (keyboard only).'
