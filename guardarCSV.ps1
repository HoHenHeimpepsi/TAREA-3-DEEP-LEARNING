param(
    [Parameter(Mandatory=$true)]
    [string]$modelo
)

Write-Host "Generando con $modelo..."

$archivoSalida = "dataset_$modelo.csv"

Get-Content -Path "PROMPT.txt" -Raw | ollama run $modelo | Out-File -FilePath $archivoSalida -Encoding utf8

# Limpiar posibles fences de markdown que algunos modelos agregan
$contenido = Get-Content -Path $archivoSalida -Raw
$contenido = $contenido -replace '```csv', '' -replace '```', ''
$contenido = $contenido.Trim()
$contenido | Out-File -FilePath $archivoSalida -Encoding utf8

Write-Host "Guardado en $archivoSalida"