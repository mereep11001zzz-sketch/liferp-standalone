$ErrorActionPreference="Stop"
foreach($name in 'face','grip','reach','shoulder','flex','hips','knees','spine'){
 & $env:HLFF -v error -y -framerate 10 -i "$env:HLW/frames/$name/%03d.png" -c:v libx264 -crf 16 -pix_fmt yuv420p -an -movflags +faststart "$env:HL13/motion/$name.mp4"
 if($LASTEXITCODE -ne 0){throw $name}
}
