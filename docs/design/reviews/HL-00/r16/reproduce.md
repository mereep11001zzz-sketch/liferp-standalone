# r16 を開く・再生成する

最初は[原本](review/masters.md)の M、F を一体ずつ Blender 4.4.0 で開く。外部ファイル参照と自動実行は不要。0〜139、10 fps。00 が外皮、01 骨、02 筋・腱、03 軟部、04 局所脂肪、05 口内、06 筋床と外層の間、07 支点、08 内部の切削用立体、09 比較群。Outliner のモニターと目を切り替える。09 は一人だけ表示する。F0 の安静時に内部を見る。外皮と眼球・口腔の動作はシェイプキーに記録し、内部の全組織は動かさない。poses.json には各コマの指示と支点。F0 で Envelope の 008 arm、090 pinch、116 face を同時に変えてゼロに戻せる。タイムライン移動で収録値に戻る。

## 取得と検算

Git LFS を利用する場合は新しい空の作業先で次の順。REV にこのレビューの固定コミットを指定。review/files.csv の各URLから同じ相対パスに保存してもよい。HTMLや小さいポインタは verify.py に通らない。

```powershell
$env:GIT_LFS_SKIP_SMUDGE='1'
git clone --single-branch -b codex/hl-00-review https://github.com/mereep11001zzz-sketch/livs.git review-copy
Set-Location review-copy
git switch --detach $REV
git lfs pull --include="docs/design/reviews/HL-00/r16/*.blend"
Set-Location docs/design/reviews/HL-00/r16
py -3.12 review/verify.py
```

## 新しい作業コピーで再計算

Windows x64、Python 3.12、[依存](tools/requirements.txt)、Zig cc、Blender 4.4.0、FFmpeg。原本や検証結果を書き替えないよう、解析用に上の r16 を別の空フォルダにコピーし、そこに移動して実行する。再生成時に作成する join.dll はソースから作る。初回の探索用ファイルを持ち込まない。

```powershell
$env:HL13=(Get-Location).Path
$env:HLW=Join-Path $env:TEMP ('hl16-'+[guid]::NewGuid())
New-Item -ItemType Directory -Path $env:HLW
$env:HLFF=(Get-Command ffmpeg).Source
$env:OPENBLAS_NUM_THREADS='1'
$env:PYTHONUTF8='1'
Set-Location tools
py -3.12 -m venv "$env:HLW/venv"
$p="$env:HLW/venv/Scripts/python.exe"
& $p -m pip install -r requirements.txt
zig cc -O3 -shared join.c -o "$env:HLW/join.dll"
$all='Mz Fz Mzlean Fzlean Mzcovered Fzcovered Mzlow Fzlow Mzbuild Fzbuild Mzthigh Fzthigh Mzcoat Fzcoat Fzsmall Fzlarge Mzshort Fzshort Mztall Fztall Mzlongleg Fzlongleg Mzframe Fzframe Mzfit Fzfit Mzmix Fzmix'.Split(' ')
& $p build.py @all
& $p apertures.py @all
& $p poses.py Mz Fz
& $p seat.py
& $p reference.py
foreach($k in 'Mz','Fz'){
 blender --factory-startup --disable-autoexec -b --python-exit-code 1 -P master.py -- $k
 blender --factory-startup --disable-autoexec -b --python-exit-code 1 -P check.py -- "audit$k" $k
 blender --factory-startup --disable-autoexec -b --python-exit-code 1 -P check.py -- "mouth$k" $k
}
foreach($pair in 'stills still','compare compare','film film','details detail','sliding constraints','reduce lod'){
 $script,$env:JOB=$pair.Split(' ')
 & $p "$script.py"
 blender --factory-startup --disable-autoexec -b --python-exit-code 1 -P plates.py
}
& $p film.py encode
& $env:HLFF -y -framerate 10 -i "$env:HLW/palms/%03d.png" -an -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart ../motion/palms.mp4
foreach($script in 'edgegap','sections','linkage','strain'){& $p "$script.py"}
foreach($g in 'M','MM','MF'){& $p bench.py $g}
& $p regenerate.py Mz Fz
& ./media.ps1
foreach($s in 'M','F'){blender --factory-startup --disable-autoexec -b "../HL-00_r16_$s.blend" --python-exit-code 1 -P reopen.py}
```

HL13 は比較用描画ツールに渡す出力先変数名。旧形状を読み込む処理はない。regen の -copy ディレクトリは照合用なので比較体の再収集より後に作る。過去の失敗図は再生成の対象外。監査用の audit の末尾には試作値が残るため F100 からは mouth を参照する。

## 個別編集

モデルを起こすのは forms.py、trunk.py、head.py、limbs.py。data/cases.json のキーは先頭の Mz/Fz を除いたもの。身長等の単位はmm、筋量と脂肪量は無次元の厚み入力。静止の層を調整するならまず値を変え、上記の build 以降を別の作業先で実行する。再生成は同じトポロジーを保証しない。

立体を直接編集する場合は HLW を設定した同じシェルから Blender を起動し、複製で骨・筋などの断面リングを編集する。頂点数、順番、各リングの平面と進行方向、断面が中心から放射状に測れる条件を維持。Object Mode で同梱 dump.py を手動実行し、外部で `& $p regenerate.py M-edit` または `F-edit` を実行。HLW の M-edit-copy または F-edit-copy に確認用 portrait.npz ができる。直接編集は支点を自動移動しない。支点を動かす場合は forms.py と付着経路を合わせる。06 は被覆の可視化で、脂肪の量を決める入力は cover.py の thickness と04の立体。出力皮膚に施した変更は再生成へ逆流しない。
