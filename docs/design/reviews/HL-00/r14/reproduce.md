# r14 ｜ 原本を開く・編集する・再生成する

[レビュー](README.md)　[原本とSHA-256](review/masters.md)　[手順に使うソース](tools)　[全ファイル](review/INDEX.md)

## 受け取り

Git LFS が使える Windows、PowerShell 7 の例。空の作業場所で実行する。配布本体を固定し、旧版の大容量ファイルは取得対象から外す。案内を含む版を固定する場合は SHA を今読んでいるレビューのコミットにする。

```powershell
$env:GIT_LFS_SKIP_SMUDGE='1'
git clone --branch codex/hl-00-review --single-branch https://github.com/mereep11001zzz-sketch/livs.git HL14-review
Set-Location HL14-review
git switch --detach 46d664df1a706f167c64993acbc60aef8a2ecd9e
Remove-Item Env:GIT_LFS_SKIP_SMUDGE
git lfs pull --include="docs/design/reviews/HL-00/r14/**" origin
Set-Location docs/design/reviews/HL-00/r14
Get-ChildItem -Filter '*.blend' | Get-FileHash -Algorithm SHA256
```

[直リンク](review/masters.md)も利用できる。Blender 4.4.0 で一体ずつ開く。自動実行は不要。編集は必ず複製で行う。再生だけなら各 blend は単独で開ける。比較原本の A・B はシェイプキーの Rest に対し一度に一つの F 値を 1 にして比較し、次に進む前に 0 に戻す。

### 基準原本

- 00 の Skin は生成済みの確認用外皮。20 fps。F1 安静、F90・116 挙上、F150〜226 表情、F230〜400 手、F410〜504 支持、F510〜612 低速、F630〜732 速め、F740〜798 棚。右記の数値は動画のフレーム番号とは別。タイムラインのマーカーごとに試験が切り替わる。
- F1で外皮を隠し、01〜07 を表示する。骨、筋、脂肪、軟部、空隙、口内、腱。08 は支点を示す Empty。内部立体は動作中も安静形。入力の記録はテキストの Internal inputs.json、Pose inputs.json、Captured anchors.json。記録や Empty の書き換えで既存動作は変わらない。
- 基準形の再生成は各原本と同じ階層に [tools](tools) を置く。Windows x64、Python 3.12 と py ランチャーを使う。配布した env13.dll はこのプロジェクトの距離評価器で、[Cソース](tools/envelope.c)を同梱。モデルを内蔵していない。依存は [固定一覧](tools/requirements.txt)。外部 Python 用の依存を別フォルダにインストールする。

```powershell
$deps=Join-Path $env:TEMP 'HL14-review-packages'
py -3.12 -m pip install --target $deps --only-binary=:all: --no-deps -r tools/requirements.txt
$env:PYTHONPATH=$deps
$env:PYTHONUTF8='1'
$env:OPENBLAS_NUM_THREADS='1'
$bl='C:\Program Files\Blender Foundation\Blender 4.4\blender.exe'
& $bl --factory-startup --disable-autoexec (Resolve-Path HL-00_r14_F.blend)
```

1. 内部の Pectoralis.L を選ぶ。編集モードで筋腹の断面を少し前後に動かし、オブジェクトモードへ戻る。頂点順と断面数は保持し、リングが交差しない範囲で編集する。blend_mm が接合幅、cover_mm が被覆厚。表面の Skin は変更しない。
2. Blender のテキストエディターで同梱の 01 Regenerate.py を確認して実行する。外部 Python が一時領域から各立体を読み、Generated preview を作る。元の Skin は非表示になる。重ねて表示しない。試験の前に一度、未編集で同じ操作を行うと比較しやすい。
3. プレビューは高密度の静止形。収録された動作を確認するにはプレビューを隠し、Skin の表示を戻す。永続的な寸法変更と動作の再計算には下記の入力から作り直す。直接編集したプレビューへ既存のシェイプキーを自動移植する機能はない。

## 制作用に別出力へ展開

配布ディレクトリで上の依存と環境変数を準備してから実行する。数値制御の互換名 HL12 は同梱した2つの kinematics.json を参照する。HL13 は今回の出力先。旧モデルを生成の入力にしない。保存領域とメモリに応じて同時生成数を制限する。

```powershell
$src=(Get-Location).Path
$work=Join-Path $env:TEMP ('HL14-'+[guid]::NewGuid().ToString('N'))
$env:HL13=Join-Path $work 'result'
$env:HLW=Join-Path $work 'arrays'
$env:HL12=Join-Path $env:HL13 'controls'
$env:JOBS='1'
New-Item -ItemType Directory -Path $env:HLW,$env:HL13 | Out-Null
foreach($sub in 'data','face','hand','knee','runtime','views','motion','performance'){
  New-Item -ItemType Directory -Path (Join-Path $env:HL13 $sub) | Out-Null
}
Copy-Item ./controls,./tools -Destination $env:HL13 -Recurse
Copy-Item ./data/order.json -Destination "$env:HL13/data"
Set-Location "$env:HL13/tools"
py -3.12 cohort.py Mbase
py -3.12 takes.py Mbase
py -3.12 stabilise.py apply Mbase
& $bl --factory-startup -b -t 4 --python-exit-code 1 -P native.py -- adult 3.8 Mbase
& $bl --factory-startup --disable-autoexec -b "$env:HL13/HL-00_r14_M.blend" -t 4 --python-exit-code 1 -P open.py
py -3.12 compare.py Mbase adult 3.8
```

上は男性1体。女性は Mbase を Fbase にする。stabilise は短い辺が検出されたときだけに作用する。体格の寸法や範囲は [cohort.py](tools/cohort.py) の samples と [入力表](inputs.md)。計算途中の npy は中間ファイル。大きいため、原本・手順・結果から区別している。

## 全条件を再試験する順序

複数人をまとめる場合も上と同じ新規の出力先から始める。以下の Blender 呼び出しには上と同じオプションを付ける。原本指定があるものだけファイルを開く。

1. `py -3.12 cohort.py all` → `py -3.12 cohort.py sum`。各 base は `takes.py Mbase` または `takes.py Fbase`、複合は各々 `takes.py MA compound` の要領で MA・MB・FA・FB を収録。全身の接続を `stabilise.py inspect Mbase Fbase MA MB FA FB` で確認後、`stabilise.py apply Mbase MA`。短辺を除き、全収録キーに同じ頂点索引を適用。
2. 上記 native、open、compare を男女に行う。各性の比較原本は Blender の `-P catalog.py -- M` と `-- F`。いずれも既存の同名原本を避ける。各基準原本を一体ずつ開いて `-P skincheck.py`、続いて別プロセスで `-P extract.py`。静止入力復帰、属性、詳細化前後の外皮を照合する。
3. `py -3.12 history.py` と `py -3.12 facefull.py`。Blender の `-P checkmotion.py -- Mbase Fbase MA MB FA FB`。初期試験と区別するため自分の出力先の contact を使う。限定部位だけ再試験するには PART を face-hand に設定して assess.py。breast.py を Python で実行後、Blender で tissuecheck.py。
4. `py -3.12 export13.py Mbase Fbase MA MB FA FB` → Blender で guard.py、lodQA.py の順に同じ6名を `--` 以後に渡す。Python で lodGap.py → ledger.py。計測は [performance の手順](performance/README.md)。loadtest.py は旧測定用。採用した測定は performance.py。
5. 静止画は Python で blind.py、breast.py、review.py を実行し、環境変数 JOB を sets、tissue、still に切り替えて各回 Blender で plates.py。動画は JOB を films にし、同じ描画の後に HLFF に FFmpeg 実行ファイルの絶対パスを設定して `py -3.12 review.py encode`。画像・動画の検査は PowerShell で media.ps1。左右比較には先に [r13の固定原本](https://github.com/mereep11001zzz-sketch/livs/blob/b1f1bf80de11a8db2c36d90196a325fffb035b7c/docs/design/reviews/HL-00/r13/review/masters.md)を一体ずつ Blender で開き `-P reference.py` を実行する。比較がない場合は still と match を飛ばせる。match.py → JOB=match、additional.py → JOB=extra-plates、distance.py → JOB=distance も同じ手順。
6. 出力条件と順序の記録は [data](data)。差分前の失敗案は当時の画像・数値を保存した。最終コードで過去の不具合を完全に復元することは目的に含めていない。配布結果の確認のみなら [check.py](review/check.py) を `-P` で各原本に使い、R14_VALIDATED を確認する。配布直下に tools と data/measures.csv が必要。
