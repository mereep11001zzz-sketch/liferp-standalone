# Use an independent r18 checkout and a fresh scratch directory.
param([Parameter(Mandatory)][string]$Python,[Parameter(Mandatory)][string]$Scratch,[string]$Comparison='',[string]$Blender='blender',[string]$Encoder='ffmpeg')
$ErrorActionPreference='Stop'
$PSNativeCommandUseErrorActionPreference=$true
Set-Location $PSScriptRoot
if(Test-Path $Scratch){throw 'Use a new scratch path.'}
$env:HLW=(New-Item -ItemType Directory $Scratch).FullName
$env:HL13=(Resolve-Path '..').Path
$env:HLFF=$Encoder
$env:PREVIOUS=$Comparison
$env:REPORTS="$env:HL13/data/open"
$env:DUMP="$env:HLW/dump"
$env:PYTHONUTF8='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:JOBS='2'
zig cc -O3 -shared join.c -o "$env:HLW/join.dll"
function Start-StudyBatch($file,$keys) {
 & $Blender --factory-startup --disable-autoexec -b -t 5 --python-exit-code 1 -P $file -- @keys
}
function Start-PlateRender($job) {
 $env:JOB=$job
 Start-StudyBatch plates.py @()
}
$proof='Mp Fp Mpm Fpm Mpf Fpf Mpmf Fpmf Mph Fph Mpl Fpl'.Split(' ')
$all='Mz Fz Mzs Fzs Mzt Fzt Mzr Fzr Mzm Fzm Mzf Fzf'.Split(' ')
& $Python build.py @proof
& $Python rig.py @proof
Start-StudyBatch stage.py @('M','F')
& $Python sections.py
Start-PlateRender trials
& $Python build.py @all
& $Python rig.py @all
Start-StudyBatch full.py $all
Start-StudyBatch check.py $all
foreach($mode in '1','2'){
 $cases=@(Get-ChildItem ../data/?z?-test.csv | Where-Object {Import-Csv $_.FullName|Where-Object {[int]$_.shoulder -gt 0}} | ForEach-Object {$_.Name.Substring(0,3)})
 if($cases.Count){
  & $Python resolve.py $mode @cases
  Start-StudyBatch full.py $cases
  Start-StudyBatch check.py $cases
 }
}
# Revert the unsuccessful second trial on any still-failing variant.
$unresolved=@(Get-ChildItem ../data/?z?-test.csv | Where-Object {Import-Csv $_.FullName|Where-Object {[int]$_.shoulder -gt 0}} | ForEach-Object {$_.Name.Substring(0,3)})
if($unresolved.Count){
 & $Python rig.py @unresolved
 Start-StudyBatch full.py $unresolved
 Start-StudyBatch check.py $unresolved
}
Start-StudyBatch cases.py @()
& $Python defects.py
Start-PlateRender defects
& $Python reduce.py Mz Fz
Start-StudyBatch compact.py @()
& $Python contact.py Mz Fz MzNear FzNear MzFar FzFar
foreach($f in (Get-ChildItem -LiteralPath $env:HL13 -Filter '*.blend' -Recurse)){
 & $Blender --factory-startup --disable-autoexec -b $f.FullName --python-exit-code 1 -P reopen.py
 if($f.Name -match '^HL-00_r18_[MF].blend$'){
  & $Blender --factory-startup --disable-autoexec -b $f.FullName --python-exit-code 1 -P between.py
 }
}
& $Python localedit.py
Start-PlateRender edit
& $Python display.py Mz Fz
Start-PlateRender display
& $Python linkage.py
Start-PlateRender linkage
& $Python compare.py
Start-PlateRender compare
& $Python review.py stage
Start-PlateRender review
& $Python movie.py
Start-PlateRender movie
& ./movie.ps1
& $Python breakdown.py
& $Python bench.py
& ./media.ps1
