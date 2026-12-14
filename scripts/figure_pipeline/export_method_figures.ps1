param(
    [string]$DrawioExe = $env:DRAWIO_EXE
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
if (-not $DrawioExe) {
    $command = Get-Command 'draw.io.exe' -ErrorAction SilentlyContinue
    if (-not $command) { $command = Get-Command 'draw.io' -ErrorAction SilentlyContinue }
    if (-not $command) { throw 'Set DRAWIO_EXE or add draw.io.exe to PATH.' }
    $DrawioExe = $command.Source
}
$names = @(
    'Fig1_Orion_Flow',
    'TCRG_Method_With_Preprocessing_Reference_Palette',
    '02_TCRG_window_weighting_TNR',
    '03_PMCF_multimodal_forecasting_TNR',
    '04_BERT_ViT_encoder_mechanisms_TNR'
)
$dir = Join-Path $root 'figure\tsg_methods'
foreach ($name in $names) {
    $source = Join-Path $dir "$name.drawio"
    if (-not (Test-Path -LiteralPath $source)) { throw "Missing editable source: $source" }
    foreach ($format in @('pdf', 'png')) {
        $target = Join-Path $dir "$name.$format"
        $args = @('--disable-gpu','--export','--format',$format,'--crop','--border','8','--output',$target,$source)
        if ($format -eq 'png') { $args = @('--disable-gpu','--export','--format','png','--scale','2','--crop','--border','8','--output',$target,$source) }
        $process = Start-Process -FilePath $DrawioExe -ArgumentList $args -WindowStyle Hidden -PassThru -Wait
        if ($process.ExitCode -ne 0) { throw "draw.io export failed for $name ($format)." }
    }
}
$master = Join-Path $dir 'RMPF-Orion_Method_Figures_Black.drawio'
$masterPdf = Join-Path $dir 'RMPF-Orion_Method_Figures_Black.pdf'
$process = Start-Process -FilePath $DrawioExe -ArgumentList @('--disable-gpu','--export','--format','pdf','--all-pages','--crop','--border','8','--output',$masterPdf,$master) -WindowStyle Hidden -PassThru -Wait
if ($process.ExitCode -ne 0) { throw 'draw.io export failed for the four-page method figure set.' }
Write-Host 'Exported Fig. 1–4 and the four-page editable figure set.'

