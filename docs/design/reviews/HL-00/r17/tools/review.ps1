# Run on a working copy. Requires Windows PowerShell 7, venv with requirements, zig, blender and ffmpeg.
param([Parameter(Mandatory)][string]$Python,[Parameter(Mandatory)][string]$Scratch,[string]$Comparison='')
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference=$true
Set-Location $PSScriptRoot
$env:HL13=(Resolve-Path ..).Path
if(Test-Path $Scratch){throw 'Choose a fresh scratch folder'}
New-Item -ItemType Directory $Scratch | Out-Null
$env:HLW=(Resolve-Path $Scratch).Path
$env:OPENBLAS_NUM_THREADS='1'
$env:PYTHONUTF8='1'
$env:HLFF=(Get-Command ffmpeg).Source
$env:JOBS='2'
function Invoke-BlenderTest([string]$File,[string[]]$Keys=@()){
 blender --factory-startup --disable-autoexec -b -t 5 --python-exit-code 1 -P $File -- @Keys
}
function Export-PlateSet([string]$Job){
 $env:JOB=$Job
 Invoke-BlenderTest plates.py
}
function Export-Clip([string]$Name){
 & $env:HLFF -y -v error -framerate 10 -i "$env:HLW/$Name/%03d.png" -an -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart "$env:HL13/motion/$Name.mp4"
}
zig cc -O3 -shared join.c -o "$env:HLW/join.dll"
$Keys='Mz Fz Mzlean Fzlean Mzcovered Fzcovered Mzlow Fzlow Mzbuild Fzbuild Mzthigh Fzthigh Fzsmall Fzlarge Mzshort Fzshort Mztall Fztall Mzlongleg Fzlongleg Mzframe Fzframe Mzfit Fzfit Mzdeep Fzdeep Mzmix Fzmix'.Split(' ')
& $Python build.py @Keys
& $Python apertures.py @Keys
& $Python poses.py Mz Fz
$flag=@('--new-only')
if($Comparison){
 $flag=@()
 $env:HLBASE=(Resolve-Path $Comparison).Path
 foreach($s in 'M','F'){
  New-Item -ItemType Directory "$env:HLW/${s}a" | Out-Null
  foreach($file in 'parts.json','solid.npz','boundaries.json','bed.npz','dense.npz','base.npz','rest.npz','portrait.npz'){
   Copy-Item -LiteralPath "$env:HLBASE/${s}z/$file" -Destination "$env:HLW/${s}a"
  }
 }
}
& $Python separate.py @flag
& $Python reference.py
foreach($key in 'Mz','Fz'){
 Invoke-BlenderTest master.py @($key)
 Invoke-BlenderTest check.py @("audit$key",$key)
}
Invoke-BlenderTest check.py @('mouthFinal','Mz','Fz')
& $Python combine.py
Invoke-BlenderTest opposition.py $flag
& $Python matched.py sizes
Invoke-BlenderTest contact.py
foreach($n in 'edgegap','strain','linkage','sections'){& $Python "$n.py"}
foreach($pair in 'stills still','compare compare','details detail','film film','isolates isolates'){
 $file,$job=$pair.Split(' ')
 & $Python "$file.py"
 Export-PlateSet $job
}
Export-PlateSet support
Export-PlateSet inner
& $Python film.py encode
Export-Clip palms
Export-Clip below
if($Comparison){
 & $Python matched.py
 Export-PlateSet matched
 Export-Clip arms
 Export-Clip split
 & $Python cutaway.py
 Export-PlateSet cutaway
}
foreach($n in 'Mnear','Mfar','Fnear','Ffar'){Copy-Item "../data/$n.json" "$env:HLW/$n.json"}
& $Python reduce.py
Invoke-BlenderTest runtime_test.py @('Final')
Export-PlateSet lod
foreach($g in 'M','MM','MF'){& $Python bench.py $g}
& $Python regenerate.py Mz Fz
foreach($s in 'M','F'){blender --factory-startup --disable-autoexec -b "../HL-00_r17_$s.blend" --python-exit-code 1 -P reopen.py}
& ./media.ps1
