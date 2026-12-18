# HL-00 r13 ｜ 全成果物の索引

**採用保留**　[比較と動画の入口](../README.md) ・ [制作判定](../verification.md) ・ [原本の固定リンクとハッシュ](masters.md)

制作保存点の483件に、作業環境で照合したリーチ修正前の原本2件を加えた。合計 **485件、2,453,383,113 bytes**。この一覧と配布用の補助ファイルは別集計。各ページのリンクは同じ成果物コミットに固定している。

[完全一覧 CSV](files.csv) ・ [SHA256SUMS](SHA256SUMS) ・ [制作時の索引](https://github.com/mereep11001zzz-sketch/livs/blob/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/README.md)

|分類|件数|サイズ（bytes）|
|---|---:|---:|
|[Blender 編集原本・比較原本](masters.md)|8|2,198,107,675|
|[比較画像](views.md)|278|236,156,986|
|[動作動画](motion.md)|7|3,777,148|
|[制作時の文書](docs.md)|9|49,617|
|[生成・検査・出力ツール](tools.md)|64|275,355|
|[入力・検証ログと判定表](data.md)|89|1,189,216|
|[軽量モデルと姿勢データ](runtime.md)|30|13,827,116|

## GitHubからの取得検査

[485件の検査結果](receipt.csv)　成果物コミット `b27bc9e0bbe665472a7888b23595ff1cd23f8a2c` を、制作元とオブジェクトを共有しない新規クローンに取得。Gitの認証ヘルパーを使わず全件を読み出し、実ファイルのサイズとSHA-256を照合した。

- 通常ファイル477件は、固定ダウンロードURLからも全バイトを取得して照合した。原本8件の固定配信URLは先頭1,024バイトと総サイズを検査。これとは別にGit LFSで全バイトを取得し、LFSポインタ内のサイズ・ハッシュと一致した。
- 取得した原本をBlender 4.4.0で一つずつ、自動スクリプト無効で読み込んだ。画像278枚を開き、MP4 7本は合計344フレームを最後まで復号した。再制作と再レンダーは行っていない。
- receipt.csv の HTTP 206 は範囲取得を表す。git_content はLFSも含む実ファイル全体の検査。skin_keys は比較原本では各人の確認用キーを合計した数。再生・採用の合否は[制作時の台帳](../verification.md)を参照。

## どこまで確認したか

- **制作済み**　男女の内部立体・生成外皮、各20条件の比較原本、全身動作と軽量書き出し。制作時の技術判定は[台帳](../verification.md)、負荷条件は[実測](../runtime.md)に示す。
- **比較専用**　pilot は胸肩まで。comparison/before-reach-fix は棚の修正前。最終版と安静形状は同じで、皮膚の形状キー351個のうち男性30、女性28個がF740〜798で異なる。[照合結果](reach-keys.json)。比較用を基準原本に使わない。
- **要修正・未達**　深い着座の膝、脇・胸、顔と一部の個人差。斜め前129°は未達。固定棚の接近とは別試験。近景16人の同期差し替えは暫定目安を超過。
- **未検証**　実ゲームでの負荷・全動作、実荷重・摩擦、iPhone実機。制作上の判定とファイル取得の成否は別に扱う。

## 原本を取得する

Git LFSを導入した新しい作業フォルダで実行する。ZIPでは原本がポインタになる場合がある。次のコマンドでは制作時のREADMEも元の状態で照合できる。

```sh
git clone --config core.autocrlf=false --single-branch --branch codex/hl-00-review https://github.com/mereep11001zzz-sketch/livs.git livs-r13
cd livs-r13
git lfs install --local
git switch --detach b27bc9e0bbe665472a7888b23595ff1cd23f8a2c
git lfs pull origin
git lfs fsck
cd docs/design/reviews/HL-00/r13
git show origin/codex/hl-00-review:docs/design/reviews/HL-00/r13/review/SHA256SUMS | sha256sum -c -
```

制作時のファイルは成果物コミット `b27bc9e0bbe665472a7888b23595ff1cd23f8a2c` の内容。配布版ではREADMEの冒頭に入口を追加し、元のREADMEも [制作時の索引](../production-index.md) として同じバイト列で残した。制作時のローカル履歴はGitHubの履歴に含めていない。

## 制作元と再現の補足

- ローカルの codex/hl-00-review、制作保存点 `9d2f3e2339380d8c898e1a93075fa04be51cc467`。原本保存点 `81df64a3d8e14c5fc4e9f99e7f686e3e0e235a03`。Windows、Blender 4.4.0。配布用ブランチは `67f4011d742aa797725b72e81beba644018cd39b` から分離した。
- [再生成手順](../reproduce.md) は制作時の記録。腕の制御で読み込む frame、armL、plane の3列を r13 の data/M-dims.json と F-dims.json の command と照合し、[男性](arm-inputs/data/M/kinematics.json)・[女性](arm-inputs/data/F/kinematics.json) に各47行を収録。新規のローカル複製で tools/rebuild.ps1 の HL12 の参照先を `$env:HL12=Join-Path $root "review/arm-inputs"` に変更すれば、この入力を指定できる。旧版そのものを開く old.py は別途旧版が必要。今回の配布では再生成や再レンダーを行っていない。
- 原本の取得確認は編集・実行とは分けている。ツールの実行前にソースと依存環境を確認する。付属DLLのソースは [envelope.c](../tools/envelope.c)。
- 保存点に含まれない一時キャッシュ、診断用の縮小コピー、動画の分解フレーム、個人環境のログ、依存ライブラリは配布対象に数えない。参照文献はリンクのみ。
