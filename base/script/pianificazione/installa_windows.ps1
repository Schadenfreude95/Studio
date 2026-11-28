# Installa l'attività programmata su Windows (Utilità di pianificazione, utente corrente).
# Uso: powershell -ExecutionPolicy Bypass -File base\script\pianificazione\installa_windows.ps1
$ErrorActionPreference = "Stop"
$Radice = (Resolve-Path "$PSScriptRoot\..\..\..").Path
$Py = (Get-Command pythonw -ErrorAction SilentlyContinue).Source
if (-not $Py) { $Py = (Get-Command python).Source }
$Script = Join-Path $Radice "base\script\pianificazione\esegui_attivita.py"
$Minuti = & python -c "import sys;sys.path.insert(0,r'$Radice\base\script');from comuni import config;print(config()['pianificazione']['intervallo_controllo_minuti'])"
$Azione = New-ScheduledTaskAction -Execute $Py -Argument "`"$Script`" --controlla" -WorkingDirectory $Radice
$Ripeti = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes $Minuti)
$Accesso = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$Impost = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 3) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "SistemaPresentazioni-Attivita" -Action $Azione -Trigger @($Ripeti, $Accesso) -Settings $Impost -Description "Ottimizzazione e auto-miglioramento del sistema presentazioni" -Force | Out-Null
$Claude = (Get-Command claude -ErrorAction SilentlyContinue).Source
Write-Output "OK attività installata (controllo ogni $Minuti minuti e all'accesso)"
Write-Output "claude: $(if ($Claude) { $Claude } else { 'NON TROVATO' })"
