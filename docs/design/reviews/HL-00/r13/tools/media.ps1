$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$out=$env:HL13
$ff=$env:HLFF
$rows=foreach($p in (Get-ChildItem "$out/views","$out/motion" -File | Sort-Object Name)){
 $res='';$frames=1
 if ($p.Extension -eq '.png'){
  $bmp=[System.Drawing.Bitmap]::FromFile($p.FullName)
  try {
   $res="$($bmp.Width)x$($bmp.Height)"
   $small=[Drawing.Bitmap]::new($bmp,32,32)
   $null=$small.GetPixel(14,15)
   $small.Dispose()
  }finally{$bmp.Dispose()}
 }elseif ($p.Extension -eq '.mp4'){
  $progress=& $ff -v error -xerror -progress pipe:1 -i $p.FullName -f null -
  if ($LASTEXITCODE -or $progress[-1] -ne 'progress=end'){throw $p.Name}
  $frames=[int](@($progress|Where-Object {$_ -like 'frame=*'})[-1].Split('=')[1])
  if($frames -lt 1){throw $p.Name}
 }else{continue}
 [PSCustomObject]@{file=$p.Directory.Name+'/'+$p.Name;size=$res;frames=$frames;sha256=(Get-FileHash -LiteralPath $p.FullName).Hash}
}
$rows | Export-Csv -LiteralPath "$out/data/media.csv" -Encoding UTF8 -NoTypeInformation
$rows.Count
$rows | Where-Object frames -gt 1 | Select-Object file,frames
