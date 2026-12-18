$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$base=$env:HLW
$dest=Join-Path $env:HL13 'knee'
$bitmap=[Drawing.Bitmap]::new(1560,1330)
$g=[Drawing.Graphics]::FromImage($bitmap)
$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
function Write-HL14Label([string]$s,[int]$x,[int]$y,[int]$sz,[string]$color='#173048'){
 $brush=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($color))
 $font=[Drawing.Font]::new('Yu Gothic',$sz,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel)
 $g.DrawString($s,$font,$brush,$x,$y)
 $font.Dispose()
 $brush.Dispose()
}
$g.Clear([Drawing.ColorTranslator]::FromHtml('#FAF9F6'))
$palette=@{fat='#DFA957';bone='#F5E8D1';muscle='#BD6760';tendon='#64A4BA';soft='#B37799'}
function New-HL14Contour($loop,$cx,$cy){
 $pts=[Drawing.PointF[]]::new($loop.Count)
 for($j=0;$j -lt $loop.Count;$j++){
  $x=$cx+2.18*($loop[$j][0]-92)
  $y=$cy+2.18*$loop[$j][1]
  $pts[$j]=[Drawing.PointF]::new($x,$y)
 }
 return ,$pts
}
Write-HL14Label 'HL-00   /   r14      +      左大腿の中間断面' 62 40 34
Write-HL14Label '上が前方、右が外側。骨格は各行で固定。数値は皮膚の外周・左右径・前後径（mm）。' 62 98 24
Write-HL14Label '基準' 273 164 27
Write-HL14Label '筋量のみ' 718 164 27
Write-HL14Label '同程度の外周になる局所脂肪' 1099 164 27
$ink=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#153448'),3.8)
$hint=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#788D99'),1.6)
$hint.DashStyle=[Drawing.Drawing2D.DashStyle]::Dash
foreach($s in 'M','F'){
 $cy=431+512*($s -eq 'F')
 $cx=302
 $ref=Get-Content "$base/${s}reference.json" -Raw|ConvertFrom-Json
 Write-HL14Label $(if($s -eq 'M'){'男性'}else{'女性'}) 36 ($cy-54) 28 '#147B76'
 Write-HL14Label ('Z '+$ref.h) 26 $cy 18
 foreach($n in 'reference','quad','subcutaneous'){
  $file=Get-Content "$base/$s$n.json" -Raw|ConvertFrom-Json
  foreach($k in 'fat','muscle','soft','tendon','bone'){
   $tone=[Drawing.ColorTranslator]::FromHtml($palette[$k]);$brush=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(166,$tone))
   $line=[Drawing.Pen]::new([Drawing.Color]::FromArgb(128,136,94,68),1.4)
   foreach($curve in $file.curves){
    if($curve[0] -ne $k){continue}
    $ps=New-HL14Contour $curve[2] $cx $cy
    $g.FillPolygon($brush,$ps)
    $g.DrawPolygon($line,$ps)
   }
   $brush.Dispose();$line.Dispose()
  }
  $points=New-HL14Contour $file.skin $cx $cy
  $g.DrawPolygon($ink,$points)
  if($n -ne 'reference'){$g.DrawPolygon($hint,(New-HL14Contour $ref.skin $cx $cy))}
  Write-HL14Label ('{0:N1}    /    {1:N1}    /    {2:N1}' -f $file.perimeter,$file.width,$file.depth) ($cx-146) ($cy+200) 23
  $cx+=479
 }
}
Write-HL14Label '骨' 90 1227 24 '#9D8050'
Write-HL14Label '筋肉' 225 1227 24 '#B84E43'
Write-HL14Label '脂肪' 417 1227 24 '#C47E1C'
Write-HL14Label '実線　生成した皮膚' 639 1227 24
Write-HL14Label '破線　基準の皮膚' 1050 1227 24 '#667F90'
Write-HL14Label '内部の占有域には重なりがあり、面積比は組織の重量を示さない。' 91 1279 18
$bitmap.Save("$dest/cross.png",[Drawing.Imaging.ImageFormat]::Png)
$ink.Dispose();$hint.Dispose();$bitmap.Dispose();$g.Dispose()
