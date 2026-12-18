# r15 ｜ 取得と再生成

[原本の直接取得・サイズ・SHA-256](review/masters.md)・[データ一覧](review/INDEX.md)・[部位別評価](verification.md)

## まず現物を見る

Windows で Blender 4.4.0 を使用。原本は一つずつ開く。外部アセットや自動実行は不要。編集時は複製を保存する。上のリンクで取得したファイルが数百バイトの文字列であれば LFS ポインタなので開かない。

1. F1 で Outliner の 01 だけを表示。02 腱と軟骨、03 筋肉、04 脂肪、05 軟部、06 眼球を順に戻す。07 は安静時の目印。層を隠すときは形を見たい範囲に合わせる。SCM、骨の各部分、筋束、脂肪は別オブジェクト。
2. 00 のモニターアイコンを有効にしてから眼瞼の縁と腹部の局所外皮を見る。非表示のまま依存グラフを読むとまぶたの安静形が返る。08 は各腹部例の立体と横にずらした試料。独立した4コレクションを一つずつ表示する。09 は女性の胸部、10 は頭部、11 は大腿。比較群を表示するときは基準を隠す。
3. F80〜90と106〜116は別指令。F150〜226は表情、410〜420は支持側移動、482〜492はしゃがみ、534〜544は着座姿勢。試験と試験の間は切り替え区間。基準に戻すにはF1。原本には内部の座標をシェイプキーとして記録し、各試験の間を線形補間した。動画の戻りは同じ中間標本を逆順に表示する検査で、独立した離座制御の実証ではない。
4. 局所試験はF1で Subcutaneous trunk の外側の頂点を前へ数mm動かし、オブジェクトモードでテキスト 01 Panels.py を読んで実行。Abdominal sample を確認。眼瞼は Upper / Lower tarsal support.L または .R を同じ方法で変更できる。頂点の順序と数は維持する。直接編集は安静形の試験。全動作や別の組織まで自動で伝播しない。筋入力から脂肪層まで再計算する場合は下記の生成工程を使う。

## 別ディレクトリから計算する

配布した r15 ディレクトリを起点に PowerShell 7、Windows x64、Python 3.12、Blender 4.4、FFmpeg を使用。Git経由で取得する場合はレビューの完全SHAを指定し、Git LFSで r15 のみ取得する。新しい空フォルダで実行する。

```powershell
$env:GIT_LFS_SKIP_SMUDGE='1'
git clone --single-branch --branch codex/hl-00-review https://github.com/mereep11001zzz-sketch/livs.git HL-review
Set-Location HL-review
# 固定時は git switch --detach にレビューの完全SHAを渡す
Remove-Item Env:GIT_LFS_SKIP_SMUDGE
git lfs pull --include="docs/design/reviews/HL-00/r15/**" origin
Set-Location docs/design/reviews/HL-00/r15
py -3.12 review/verify.py
```

外部 Python の依存を原本から分離する。原本の再読込試験だけなら PYTHONPATH、外部 Python パッケージ、FFmpeg は不要。HLW は新規の書き込み先に設定する。

```powershell
$here=(Get-Location).Path
$bl='C:\Program Files\Blender Foundation\Blender 4.4\blender.exe'
$root=Join-Path $env:TEMP ('HL15-'+[guid]::NewGuid().ToString('N'))
$env:HLW=Join-Path $root 'work'
$env:HL13=Join-Path $root 'result'
New-Item -ItemType Directory $env:HLW,$env:HL13|Out-Null
foreach($s in 'M','F'){
  & $bl --factory-startup --disable-autoexec -b "$here/HL-00_r15_$s.blend" -t 4 --python-exit-code 1 -P "$here/tools/readback.py"
}
$env:HLFF=(Get-Command ffmpeg).Source
$env:PYTHONUTF8='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:PYTHONPATH=Join-Path $root 'packages'
py -3.12 -m pip install --target $env:PYTHONPATH --only-binary=:all: --no-deps -r tools/requirements.txt
Copy-Item tools $env:HL13 -Recurse
foreach($sub in 'data','motion','views','exports'){
  New-Item -ItemType Directory "$env:HL13/$sub"|Out-Null
}
Copy-Item data/M.json,data/F.json "$env:HL13/data"
Set-Location "$env:HL13/tools"
py -3.12 timeline.py refresh
py -3.12 compare.py
& $bl -b --factory-startup --python-exit-code 1 -P inspect15.py -- current
& $bl -b --factory-startup --python-exit-code 1 -P inspect15.py -- intermediate
& $bl -b --factory-startup --python-exit-code 1 -P wallcheck.py
py -3.12 samples.py
```

HL13 は比較描画器と媒体検査の互換変数名で、今回の出力先を指す。必要な比較元の座標と指示は data/M.json、F.json に入っている。制作時の比較画像を同じ構成で得る場合に限り [r14原本](https://github.com/mereep11001zzz-sketch/livs/blob/2b021593003add373a59896aaf3f9e7655fbfc69/docs/design/reviews/HL-00/r14/review/masters.md)の標準2件を別々に開き、reference.py を -P で実行する。続いて sections.py、display.py all legs chest belly head、JOB=draft で Blender の plates.py の順。preview.py と同じ描画で姿勢図。各図の姿勢・カメラはスクリプトに記録した。

[関門](gate.md)を参照。下記は今回通した腹部中央と眼瞼に限る。比較条件は compare.py 冒頭の samples と胸部・頭部・大腿の各入力。修正前の診断画像を生成し直すと現行版となる。

```powershell
py -3.12 surface.py
foreach($s in 'M','F'){
  & $bl --factory-startup -b --python-exit-code 1 -P master.py -- $s
}
py -3.12 clips.py
foreach($jobName in 'panel','var','clips'){
  $env:JOB=$jobName
  & $bl --factory-startup -b --python-exit-code 1 -P plates.py
}
py -3.12 clips.py encode
./media.ps1
```

再開は [判定台帳](verification.md) から。tests は棄却した処理の部分記録。採用コードは tools にある。旧画像・資料や機材固有のキャッシュを新原本の依存にはしていない。
