$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Test-Path -LiteralPath '.venv\Scripts\python.exe')) {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        throw 'No se pudo crear .venv. Verifica que Python 3 esté instalado.'
    }
}
& '.\.venv\Scripts\python.exe' --version
Write-Output 'Entorno listo. Para descargar las fuentes:'
Write-Output '.\.venv\Scripts\python.exe Descargar_fuentes.py entradas'

