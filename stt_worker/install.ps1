# Noutbuk STT ishchisini o'rnatish (bir marta). PowerShell'da: .\install.ps1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Test-Path .venv)) { python -m venv .venv }
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\pip install -r requirements.txt
# faster-whisper 1.2 rasman ctranslate2>=4 talab qiladi, lekin 3.24 (CUDA 11) bilan ham ishlaydi
.\.venv\Scripts\pip install --no-deps faster-whisper==1.2.1 ctranslate2==3.24.0
if (-not (Test-Path .env)) {
  $key = .\.venv\Scripts\python -c "import secrets;print(secrets.token_urlsafe(36))"
  Copy-Item .env.example .env
  (Get-Content .env) -replace '^STT_API_KEY=.*', "STT_API_KEY=$key" | Set-Content -Encoding utf8 .env
  Write-Host "Yangi STT_API_KEY yaratildi (.env). Uni serverdagi LAPTOP_STT_SECRET ga yozing."
}
Write-Host "Tayyor. Ishga tushirish: .\start.ps1"
