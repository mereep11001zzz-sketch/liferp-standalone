# 再取得・操作・再生成

[レビュー](README.md)　[原本サイズとハッシュ](review/masters.md)　[全件索引](review/INDEX.md)

### 初めて開く場合

1. 原本表の M または F を1体ずつ Blender 4.4.0 で開く。スクリプトの自動実行は不要。安静はF0。コレクション 01〜05 は内部編集用。06 は浅い被覆の直前、07 は一部の動く骨と筋腱。内部を見るときは外皮と Ocular oral を隠し、対応するコレクションのモニターをオンにする。07は表示用複製。編集は01〜05側で行う。
2. タイムラインは10 fps。0–19 挙上、20–39 肘、40–59 前腕の回旋、60–79 握り、80–99 瞬きと笑い、100–119 顎、120–139 股、140–159 しゃがみ、160–179 体幹。Controllerを選びポーズモードで上腕・前腕・指・Mandibleを操作。blink と smile はカスタムプロパティ。既存キーに戻すには別フレームを経てF0へ。形状キーのため回転モードはQuaternionを保持する。
3. people と proof は一度に1コレクションだけ表示する。people の初期表示は z、proof は p。Fzr は F の people で zr を選んでF6・11。軽量原本は exports。球は測距用で、動画と数値は contact.py で再現する。

### 固定取得

[レビュー作業ブランチ](https://github.com/mereep11001zzz-sketch/livs/tree/codex/hl-00-review)の新規クローンで作業するか、[全件CSV](review/files.csv)の download_url を相対パスどおりに保存する。大容量は media.githubusercontent.com の実体を使う。Git LFS の場合は取得したクローンで次を実行する。ファイル照合は索引のあるリビジョンで行う。

```powershell
git lfs pull --include="docs/design/reviews/HL-00/r18/*.blend,docs/design/reviews/HL-00/r18/exports/*.blend"
Set-Location docs/design/reviews/HL-00/r18
py -3.12 review/verify.py .
```

### 作り直す場合

レビューの複製で実行。Windows x64、PowerShell 7、Python 3.12、[依存](tools/requirements.txt)、Blender 4.4、FFmpeg、Zig cc。zig は join.c をビルドするために使う。制作時は既存の同一カーネルのDLLを作業域に読み込んだ。実行ファイルの再配布なし。描画計測はNVIDIAと nvidia-smi を使うので異なる環境なら bench.py を分けて実行する。HLWは空の作業先で、HL13は現版の出力先を指す既存変数名。

```powershell
py -3.12 -m venv .venv
$exe=(Resolve-Path .venv/Scripts/python.exe).Path
& $exe -m pip install -r tools/requirements.txt
& ./tools/run.ps1 -Python $exe -Scratch (Join-Path $env:TEMP ('hl18-'+[guid]::NewGuid()))
```

[run.ps1](tools/run.ps1) は工程の順序をまとめたもの。今回の検証は工程別に実行。パスが通らない場合は -Blender と -Encoder に実行ファイルを指定する。旧新図だけは -Comparison に r17 の作業域（Mz/portrait.npz と Fz/portrait.npz がある親）を指定する。r17の原本生成物がない場合、この図をスキップし、配布済みの比較画像を見る。失敗時の図、履歴、配布ハッシュは再生成対象外。

- 設定を変える場合は data/inputs.json を複製して変更し、build.py → rig.py → Blenderの full.py の順。設定値から骨の基準点も再計算する。全身の再保存対象は Mz と Fz、派生条件のまとめは cases.py。局所形状を変えたら bind と縮約・回帰検査をやり直す。
- 内部を直接編集する場合は複製した原本の編集モードで既存の断面リングを保ち、頂点を移動。オブジェクト変換や頂点の増減には非対応。reopen.py を -P で実行し、環境変数 DUMP へリング、REPORTS へ検査結果を出す。生成用Pythonで tools から renew.py Mz または Fz を実行後、Blenderの full.py -- Mz または Fz で保存。微小な丸め差0.001 mm以下を同値として扱う。代表実演は[localedit.py](tools/localedit.py)。
- 眼球・歯列・舌、骨長と支点は head.py、anatomy.py、limbs.py、補正は face.py と rig.py で設定。履歴依存の揺れやゲーム内の成長保存は実装していない。体型入力はJSONとBlender原本の再読込まで。
