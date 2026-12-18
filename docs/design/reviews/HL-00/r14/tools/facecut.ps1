$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$all=Get-Content "$env:HLW/face-cuts.json" -Raw|ConvertFrom-Json -NoEnumerate
$im=[Drawing.Bitmap]::new(1850,1560)
$g=[Drawing.Graphics]::FromImage($im)
function FaceColor([string]$hex){return [Drawing.ColorTranslator]::FromHtml($hex)}
function FaceText([string]$msg,[single]$x,[single]$y,[int]$size=24,[string]$hex='#243445'){
 $font=[Drawing.Font]::new('Yu Gothic',$size,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel)
 $fill=[Drawing.SolidBrush]::new((FaceColor $hex));$g.DrawString($msg,$font,$fill,$x,$y);$font.Dispose();$fill.Dispose()
}
$g.Clear((FaceColor '#f8f8f5'));$g.SmoothingMode='AntiAlias'
FaceText 'LIVS     /     HL-00     /     r14      ・      頭部の矢状断' 60 32 34
FaceText '左が顔の前方、上が頭頂。各図の下線は10 mm。内部の色面は安静時の支持域で、互いに重なる。' 60 95 23
$colors=@{bone='#957039';muscle='#AC503D';soft='#985B97';fat='#CB8C19';oral='#434597';eye='#1873A1';rest='#A6B3BD';skin='#122938';tendon='#966E62'}
$panels=@('鼻・上唇・下顎   /   安静','左眼   /   安静','左眼   /   瞬き F174')
for($j=0;$j -lt 3;$j++){FaceText $panels[$j] (112+578*$j) 157 26}
for($i=0;$i -lt 2;$i++){
 for($j=0;$j -lt 3;$j++){
  $x0=110+578*$j;$y0=221+594*$i;$midX=$x0+262;$midY=$y0+245
  if($j -eq 0){$scale=4.8;$center=-80;$h=-61}else{$scale=12.;$center=-77;$h=0}
  $g.FillRectangle([Drawing.Brushes]::White,$x0,$y0,525,493)
  $g.SetClip([Drawing.Rectangle]::new($x0,$y0,525,493))
  foreach($r in $all[$i][$j]){
   $kind=$r[0];$q=$r[2]
   $pts=[Drawing.PointF[]]::new($q.Count)
   for($ix=0;$ix -lt $q.count;$ix++){
    $x=[double]$q[$ix][0];$z=[double]$q[$ix][1]
    $pts[$ix]=[Drawing.PointF]::new(($midX+($x-$center)*$scale),($midY-($z-$h)*$scale))
   }
   $col=FaceColor $colors[$kind]
   if($kind -eq 'skin' -or $kind -eq 'eye'){$th=4.2}
   elseif($kind -eq 'rest'){$th=2.6}else{$th=1.3}
   $pen=[Drawing.Pen]::new($col,[single]$th)
   if($kind -eq 'rest'){$pen.DashStyle=[Drawing.Drawing2D.DashStyle]::Dash}
   if($kind -notin 'rest','skin'){
    $brush=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(39,$col))
    $g.FillPolygon($brush,$pts);$brush.Dispose()
   }
   $g.DrawLines($pen,$pts);$pen.Dispose()
  }
  $g.ResetClip()
  $g.FillRectangle([Drawing.Brushes]::Black,$x0,($y0+515),(10*$scale),4)
  FaceText '10 mm' (10+$x0+10*$scale) ($y0+501) 18
 }
 FaceText (@('M','F')[$i]) 32 (422+594*$i) 38 '#18736D'
}
$x0=100
foreach($key in 'bone','muscle','soft','fat','oral','eye','skin','rest'){
 $msg=@{bone='骨';muscle='筋';soft='軟部';fat='脂肪';oral='口内';eye='眼球';skin='表面';rest='安静の線'}[$key]
 FaceText $msg $x0 1430 27 $colors[$key]
 $x0+=207
}
FaceText '実測には全身版を使用。眼球の形状は一定。眼瞼の間隔は画面の線幅より狭いため、数値は full-facial.csv を参照。' 100 1500 22
$im.Save("$env:HL13/face/sections.png",[Drawing.Imaging.ImageFormat]::Png)
$im.Dispose();$g.Dispose()
