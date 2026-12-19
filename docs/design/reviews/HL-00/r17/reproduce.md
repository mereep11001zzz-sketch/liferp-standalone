# r17 の開き方と再生成

[配布原本2件](review/masters.md) のうち一体ずつ、Blender 4.4.0で開く。自動実行不要。F0〜171、10 fps。00に外皮と動作する眼球・口内、01骨、02筋腱、03支持、04局所脂肪、05口腔、06被覆前後の間隔、07支点、08切削用、09比較群。Outlinerでモニターと目の表示を切り替える。09は一体だけ表示する。補助的な単独試験は別コード。内部立体はF0の制作状態。運動は原本の外皮と眼球・口内のシェイプキーに記録。骨・筋・脂肪がすべて連続シミュレーションされる構成ではない。

F0〜19挙上、20〜39しゃがみ、40〜59着座、60〜99手、100〜139顔、140〜171股下。F0停止中に Envelope の 008 arm、090 pinch、116 face を各0.68にし、ゼロに戻して復帰を確認できる。収録キーを上書きしないよう自動キーを切る。F149は開脚、F161は片脚挙上。支点記録は内蔵 parts.json と poses.json。外部参照なし。

## 固定版を取得

空の作業先でGit LFSを有効にし、REVにレビュー入口の完全SHAを入れる。固定URLから直接取得する場合は [files.csv](review/files.csv) の相対パスを保つ。

```powershell
$env:GIT_LFS_SKIP_SMUDGE='1'
git clone --single-branch -b codex/hl-00-review https://github.com/mereep11001zzz-sketch/livs.git review-copy
Set-Location review-copy
git switch --detach $REV
git lfs pull --include="docs/design/reviews/HL-00/r17/*.blend"
Set-Location docs/design/reviews/HL-00/r17
py -3.12 review/verify.py
```

## 生成をやり直す

計算は成果物を上書きするため、r17フォルダの別コピーで行う。Windows x64、Python 3.12、PowerShell 7、Blender 4.4.0、Zig cc、FFmpeg。最後の3つをPATHへ。未使用の作業先を指定する。[実行手順](tools/review.ps1) は制作時のバッチコマンドをまとめたもの。個別に試験した工程を一括化したスクリプト自体の通し実行は未検証。

```powershell
py -3.12 -m venv .venv
$py=(Resolve-Path .venv/Scripts/python.exe).Path
& $py -m pip install -r tools/requirements.txt
$work=Join-Path $env:TEMP ('livs17-'+[guid]::NewGuid())
& ./tools/review.ps1 -Python $py -Scratch $work
```

通常はr17のみを生成する。旧新比較も作るときはr16本体 `27d50f4a8d1f397bef135c4253c891db60d83173` の tools で別のHLWに build.py Mz Fz、apertures.py Mz Fz、poses.py Mz Fz、seat.py を実行し、そのHLWを上のコマンドの -Comparison に渡す。r16 は同版の [再現手順](https://github.com/mereep11001zzz-sketch/livs/blob/cf45e496dd68ff0c71edbb3835eb29ef182c45cd/docs/design/reviews/HL-00/r16/reproduce.md) に従い join.dll を作る。Ma、Faは比較用の旧データ。HL13は描画ツールから出力先を指す変数名。r15を読み込む工程はない。試作時の失敗図は再生成対象外。

## 編集

- 形は forms、trunk、limbs、head、cover、apertures の順で定義。標準 Mz・Fz のほか [入力表](data/cases.json) のキーを z の後へ付ける。骨格はmm、筋・被覆は厚み係数、胸部の local はmm。04は局所脂肪、06は境界の確認用。連続する皮下層は cover.thickness から生成する。
- 手で内部を編集する場合は上記HLWとHL13を設定したシェルから複製を開く。リングの順序、点数と断面の向きを保ち、面の中心から半径を測れる範囲で編集する。Object Mode で原本内の dump.py を実行し、tools で `python regenerate.py M-edit` または `F-edit`。HLW 内の M-edit-copy または F-edit-copy に比較用 portrait.npz ができる。手編集で支点を変える場合は forms.py と付着位置も合わせる。外皮への手直しは取り込まない。
- 新しいトポロジーで縮約をやり直す場合は、同梱の頂点番号リスト4件を流用しない。新しい作業先で reduce.py → Blender の runtime_test.py → 問題領域を保護した再抽出の順。元の入力時は同梱の再現リストで最終形を確認できる。
- 検証は [判定台帳](verification.md) の確定ログを使用。転送の検査は [受領記録](review/receipt.json) に分けた。
