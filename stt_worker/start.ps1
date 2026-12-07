# Noutbuk STT ishchisini va jprq tunnelini ishga tushiradi, biri to'xtasa qayta ishga tushiradi.
# To'xtatish: shu oynada Ctrl+C (yoki .\stop.ps1). GPU boshqa ishga kerak bo'lsa to'xtating —
# server trafikni avtomatik Groq'ga o'tkazadi.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force logs | Out-Null

$envVars = @{}
Get-Content .env | Where-Object { $_ -match '^\s*[^#].*=' } | ForEach-Object {
    $k, $v = $_ -split '=', 2
    $envVars[$k.Trim()] = $v.Trim()
}
$port = if ($envVars.STT_PORT) { $envVars.STT_PORT } else { "8000" }
$jprq = if ($envVars.JPRQ_EXE) { $envVars.JPRQ_EXE } else { "C:\tools\jprq.exe" }

function Start-Worker {
    $p = Start-Process -FilePath ".\.venv\Scripts\python.exe" -ArgumentList "worker.py" -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput "logs\worker.out.log" -RedirectStandardError "logs\worker.log"
    try { $p.PriorityClass = "BelowNormal" } catch {}
    $p.Id | Out-File -Encoding ascii "logs\worker.pid"
    return $p
}

function Start-Tunnel {
    $p = Start-Process -FilePath $jprq -ArgumentList "http $port" -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput "logs\jprq.out.log" -RedirectStandardError "logs\jprq.log"
    $p.Id | Out-File -Encoding ascii "logs\jprq.pid"
    return $p
}

$worker = Start-Worker
Write-Host "STT ishchisi ishga tushdi (PID $($worker.Id)), model yuklanmoqda..."
$tunnel = Start-Tunnel
Write-Host "jprq tunneli ishga tushdi (PID $($tunnel.Id)) -> https://sodiqdevpython.ux.live"

try {
    while ($true) {
        Start-Sleep -Seconds 10
        if ($worker.HasExited) {
            Write-Host "$(Get-Date -Format T) STT ishchisi to'xtadi (kod $($worker.ExitCode)), qayta ishga tushirilmoqda..."
            $worker = Start-Worker
        }
        if ($tunnel.HasExited) {
            Write-Host "$(Get-Date -Format T) jprq to'xtadi, qayta ishga tushirilmoqda..."
            $tunnel = Start-Tunnel
        }
    }
}
finally {
    foreach ($p in @($worker, $tunnel)) { if ($p -and -not $p.HasExited) { Stop-Process -Id $p.Id -Force } }
    Write-Host "To'xtatildi."
}
