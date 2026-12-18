# PowerShell 7, launch from any directory. All outputs go to an UNUSED folder.
param([Parameter(Mandatory)][string]$Destination,
      [ValidateSet('M','F')][string]$Person='F',
      [string]$Blender='C:\Program Files\Blender Foundation\Blender 4.4\blender.exe',
      [switch]$CheckOnly)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
if(Test-Path -LiteralPath $Destination){throw "Specify a new output directory"}
$dest=(New-Item -ItemType Directory -Path $Destination).FullName
$env:HLW=Join-Path $dest 'work'
$env:HL13=$dest
$env:HL12=Join-Path (Split-Path -Parent $root) 'r12'
$env:PYTHONPATH="$PSScriptRoot/pydeps;$env:TEMP/livs_hl00_r01/lib;$env:TEMP/livs_hl00_r13/lib;$env:PYTHONPATH"
$env:PYTHONUTF8=1
$env:PYTHONDONTWRITEBYTECODE=1
$env:OPENBLAS_NUM_THREADS=1
foreach($d in @('data','runtime','work','tools','views','motion')){$null=New-Item -ItemType Directory -Path "$dest/$d"}
Get-ChildItem $PSScriptRoot -File | Copy-Item -Destination "$dest/tools"
Set-Location "$dest/tools"
$id=$Person+'base'
function Invoke-HLScript([string]$File,[string[]]$Arguments){
 & py -3.12 $File @Arguments
 if($LASTEXITCODE){throw "$File $Arguments"}
}
function Invoke-HLScene([string]$File,[string]$Script,[string[]]$Arguments){
 [string[]]$source=@();if($File){$source+= $File}
 & $Blender --factory-startup -b @source -t 5 --python-exit-code 1 -P $Script -- @Arguments
 if($LASTEXITCODE){throw "$Script $Arguments"}
}
if ($CheckOnly){
 $ref="$root/HL-00_r13_$Person.blend"
 Invoke-HLScene $ref 'skincheck.py' @()
 exit
}
Invoke-HLScript 'produce.py' @('3.8','adult',$id)
Invoke-HLScript 'cases13.py' @($id)
Invoke-HLScript 'takes.py' @($id)
Invoke-HLScene '' 'checkmotion.py' @($id)
Invoke-HLScene '' 'native.py' @('adult','3.8',$id)
$file="$dest/HL-00_r13_$Person.blend"
Invoke-HLScene $file 'open.py' @()
Invoke-HLScript 'compare.py' @($id,'adult','3.8')
Invoke-HLScene $file 'extract.py' @()
Invoke-HLScript 'export13.py' @($id)
Invoke-HLScene '' 'guard.py' @($id)
Invoke-HLScene '' 'lodQA.py' @($id)
Write-Output $dest
