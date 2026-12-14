$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
  & latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error maintext.tex
  if ($LASTEXITCODE -ne 0) { throw 'LaTeX build failed' }
} finally { Pop-Location }
