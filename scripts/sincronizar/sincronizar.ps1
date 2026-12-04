# Mensageiro da base Beekeeper-AI <-> GitHub (D-025)
# Roda pelo Agendador de Tarefas do Windows, sem o Claude. Uso manual:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\sincronizar\sincronizar.ps1
#
# Cada rodada:
#  1. confere que a pasta esta na main e sem merge pela metade;
#  2. verifica higiene (segredos, UTF-8) e faz commit do que mudou no notebook;
#  3. junta a main do GitHub e as branches novas da nuvem (trabalho do iPad);
#  4. verifica higiene de novo e envia a main ao GitHub.
# Qualquer problema: para sem apagar nada e escreve SINCRONIA-AVISO.txt na raiz.
# Registro: logs\sincronia.log (fora do Git).

$ErrorActionPreference = 'Continue'
$Raiz = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
Set-Location $Raiz
$env:GCM_INTERACTIVE = 'never'      # nunca abrir janela de login numa rodada automatica
$env:GIT_TERMINAL_PROMPT = '0'
$env:PYTHONUTF8 = '1'

$Aviso = Join-Path $Raiz 'SINCRONIA-AVISO.txt'
$LogDir = Join-Path $Raiz 'logs'
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$Log = Join-Path $LogDir 'sincronia.log'

function Write-Registro($texto) {
    $linha = '{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm'), $texto
    Add-Content -Path $Log -Value $linha -Encoding UTF8
}

function Stop-ComAviso($motivo) {
    $msg = @(
        "Sincronia com o GitHub PAROU em $(Get-Date -Format 'dd/MM/yyyy HH:mm').",
        "Motivo: $motivo",
        "",
        "Nada foi apagado. Abra o Claude no notebook e peca:",
        "'Resolve o aviso de sincronia da base Beekeeper-AI'."
    )
    Set-Content -Path $Aviso -Value $msg -Encoding UTF8
    Write-Registro "PAROU: $motivo"
    exit 1
}

function Invoke-Git {
    $saida = & git @args 2>&1
    $script:GitCodigo = $LASTEXITCODE
    return ($saida | Out-String).Trim()
}

function Test-Higiene {
    $saida = & py -3 scripts/verificar_higiene.py 2>&1
    if ($LASTEXITCODE -ne 0) { return ($saida | Out-String).Trim() }
    return $null
}

# 1. Estado da pasta
$ramo = Invoke-Git rev-parse --abbrev-ref HEAD
if ($ramo -ne 'main') { Stop-ComAviso "a pasta esta na branch '$ramo', nao na main." }
if ((Test-Path '.git\MERGE_HEAD') -or (Test-Path '.git\rebase-merge') -or (Test-Path '.git\rebase-apply')) {
    Stop-ComAviso 'existe uma juncao (merge) pela metade na pasta.'
}

# 2. Commit do que mudou no notebook
$mudancas = Invoke-Git status --porcelain
if ($mudancas) {
    $erro = Test-Higiene
    if ($erro) { Stop-ComAviso "a verificacao de higiene achou problema antes do commit: $erro" }
    Invoke-Git add -A | Out-Null
    Invoke-Git commit -q -m "Sincronia automatica: notebook $(Get-Date -Format 'dd/MM HH:mm')" | Out-Null
    if ($GitCodigo -ne 0) { Stop-ComAviso 'o commit das mudancas do notebook falhou.' }
    Write-Registro 'commit das mudancas do notebook'
}

# 3. Buscar o GitHub e juntar
$r = Invoke-Git fetch origin --prune
if ($GitCodigo -ne 0) { Stop-ComAviso "nao consegui falar com o GitHub (internet ou login): $r" }

$r = Invoke-Git merge --no-edit origin/main
if ($GitCodigo -ne 0) {
    Invoke-Git merge --abort | Out-Null
    Stop-ComAviso "conflito ao juntar a main do GitHub: $r"
}

# Branches da nuvem (iPad) ainda nao juntadas
$ramos = (Invoke-Git branch -r --no-merged main) -split "`n" |
    ForEach-Object { $_.Trim() } |
    Where-Object { $_ -and $_ -notmatch '->' -and $_ -ne 'origin/main' }
$conflitos = @()
foreach ($b in $ramos) {
    $r = Invoke-Git merge --no-edit $b
    if ($GitCodigo -ne 0) {
        Invoke-Git merge --abort | Out-Null
        $conflitos += $b
        Write-Registro "conflito, deixado de lado: $b"
    } else {
        Write-Registro "juntado: $b"
    }
}

# 4. Higiene e envio
$erro = Test-Higiene
if ($erro) { Stop-ComAviso "a verificacao de higiene achou problema no que veio do iPad (nao enviei): $erro" }

$atras = Invoke-Git rev-list --count origin/main..main
if ([int]$atras -gt 0) {
    $r = Invoke-Git push origin main
    if ($GitCodigo -ne 0) { Stop-ComAviso "o envio ao GitHub falhou: $r" }
    Write-Registro "enviado ao GitHub ($atras commit(s))"
}

if ($conflitos.Count -gt 0) {
    Stop-ComAviso ("conflito nestas branches do iPad, que ficaram de fora: " + ($conflitos -join ', '))
}

if (Test-Path $Aviso) { Remove-Item $Aviso -Force }
Write-Registro 'ok'
exit 0
