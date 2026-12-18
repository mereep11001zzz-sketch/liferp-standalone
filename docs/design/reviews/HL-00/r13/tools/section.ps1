Add-Type -AssemblyName System.Drawing
$im=[Drawing.Bitmap]::new(1760,1400)
$g=[Drawing.Graphics]::FromImage($im)
$g.Clear([Drawing.Color]::FromArgb(246,247,244))
$g.SmoothingMode='AntiAlias'
function Label-HL($text,$x,$y,$size,$color='#1B3744'){
 $font=[Drawing.Font]::new('Yu Gothic',$size,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel)
 $br=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($color))
 $g.DrawString($text,$font,$br,[float]$x,[float]$y)
 $font.Dispose();$br.Dispose()
}
Label-HL 'LIVS     /     01      HL-00     r13           01   先行検証' 52 32 26 '#18705F'
Label-HL '左の大胸筋だけを編集したときの横断面' 48 82 46
Label-HL '上が前方。図の右が本人の左。回転・倍率は共通。内部立体の占有域は重なりを含む。' 52 158 26
$colors=@{bone='#957342';muscle='#B23D35';fat='#E59220';soft='#884D96';tendon='#53AB8A';outer='#0D2D40';edit='#008873'}
foreach($i in 0,1){
 $s=@('M','F')[$i]
 $rows=Get-Content "$env:HLW/$s-slice.json" -Raw|ConvertFrom-Json -NoEnumerate
 Label-HL @('男性','女性')[$i] (50+860*$i) 227 32
 foreach($j in 0,1){
  Label-HL @('肩支点の下 65 mm','肩支点の下 155 mm')[$j] (50+860*$i) (299+460*$j) 24
  foreach($line in $rows[$j]){
   $type=$line[0];$color=[Drawing.ColorTranslator]::FromHtml($colors[$type])
   $pts=[Drawing.PointF[]]@($line[2]|ForEach-Object {[Drawing.PointF]::new((443+860*$i+1.17*$_[0]),(572+460*$j+1.17*$_[1]))})
   if($pts.Count -lt 3){continue}
   if($type -notin 'outer','edit'){
    $br=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(50,$color));$g.FillPolygon($br,$pts);$br.Dispose()
    $pen=[Drawing.Pen]::new($color,1.5)
   }else{$pen=[Drawing.Pen]::new($color,4.5)}
   $g.DrawLines($pen,$pts);$pen.Dispose()
  }
 }
}
$labels=@('骨・胸郭','筋','脂肪','軟部','皮膚','編集後の皮膚')
$kk=@('bone','muscle','fat','soft','outer','edit')
foreach($i in 0..5){Label-HL $labels[$i] (55+269*$i) 1260 29 $colors[$kk[$i]]}
Label-HL '内部は立体の断面、外側の2本は再生成したメッシュとの交線。線が重なる場所では基準の皮膚が上に見える。' 55 1334 25
$im.Save("$env:HL13/views/section.png",[Drawing.Imaging.ImageFormat]::Png);$im.Dispose();$g.Dispose()
