# STT ishchisi va jprq tunnelini to'xtatadi. Server trafikni avtomatik Groq'ga o'tkazadi.
Set-Location $PSScriptRoot
foreach ($name in "worker", "jprq") {
    $pidFile = "logs\$name.pid"
    if (Test-Path $pidFile) {
        $procId = [int](Get-Content $pidFile)
        try { Stop-Process -Id $procId -Force -ErrorAction Stop; Write-Host "$name to'xtatildi (PID $procId)" } catch {}
        Remove-Item $pidFile -ErrorAction SilentlyContinue
    }
}
