# LIVS ｜ ヒトリヴ HL-00 r13

**[胸](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/pilot-F-40.png)　[全身](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/distance-near1.png)　[顔](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/face-F-40.png)　[全485件の索引](review/INDEX.md)**

[編集原本8件・サイズ・SHA-256](review/masters.md)　[動画7本](review/motion.md)　[判定表](verification.md)

**レビュー用・採用保留**　膝、胸から脇、顔と肉付きの識別に要修正箇所があります。斜め前129°は未達。ゲーム本体での負荷は未検証です。

### 胸と肩

左がr12、右がr13の先行試験です。画像をタップすると原寸で開けます。

[![女性の胸郭と肩を同じ角度で比較](views/pilot-F-40.png)](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/pilot-F-40.png)

[男性](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/pilot-M-40.png)　[胸部3条件](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/sizes-F-40.png)　[挙上の動画 1.0〜2.3秒](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/motion/01-shoulder.mp4)

### 全身

同じ床と縮尺で、左から男性3人、女性3人。身長、肩、骨盤、大腿の違いを見比べてください。

[![r13の成人6人を同じ尺度で比較](views/distance-near1.png)](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/distance-near1.png)

[男性の前後比較](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/body-M-0.png)　[女性の前後比較](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/body-F-0.png)　[立ち座り 1.1〜2.7秒](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/motion/05-seat.mp4)

### 顔

左がr12、右がr13。まぶた、口角、顎から首へのつながりを確認できます。

[![顔を斜め前から比較](views/face-F-40.png)](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/face-F-40.png)

[男性](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/face-M-40.png)　[顔立ち3条件](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/views/set-F07-42.png)　[表情の動画 1.2〜3.8秒](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b27bc9e0bbe665472a7888b23595ff1cd23f8a2c/docs/design/reviews/HL-00/r13/motion/02-face.mp4)

[制作時のレビューと全動画の秒数](production-index.md) ・ [解剖の根拠](anatomy.md) ・ [入力値](inputs.md) ・ [再現手順](reproduce.md) ・ [軽量出力と負荷](runtime.md) ・ [取得と照合](review/INDEX.md)

画像はPNG、動画は音声なしのMP4です。iPhone実機での操作は未確認です。

---

# LIVS 第01章「ヒトリヴ」　HL-00 r13 レビュー索引

**制作判定は最終合格に至らず、採用保留。** 旧版の皮膚を引き継がず、男女別の内部立体から全身の皮膚を生成した。生成と編集、代表姿勢での接触、軽量出力までは実物で確認した。深い屈曲時の膝、胸の付け根から脇の面、顔や肉付きの識別、遠景の細部に残件がある。斜め前129°は未達。ゲーム本体での負荷は未検証。作風の制作・正式採用・公開は行っていない。

## まず見るもの

|見る順|資料|判断するところ|
|---|---|---|
|1|[男性の内部立体から皮膚へ](views/layers-M.png)・[女性](views/layers-F.png)・[大胸筋を一つだけ編集した断面](views/section.png)|骨、筋と腱、軟部と脂肪を加えた状態、抽出した外形。断面では変更側と反対側を見比べる。|
|2|[男性全身](views/body-M-0.png)・[女性全身](views/body-F-40.png)・[男性顔](views/face-M-40.png)・[女性顔](views/face-F-40.png)・[女性胸部3条件](views/sizes-F-40.png)|全身と顔の2列図は左r12、右r13。胸部は左から小・中・大。内側の溝と付け根、頬、口角、顎を確認。|
|3|[男女6人の近景](views/distance-near1.png)・[遠景](views/distance-far1.png)・[遠景のしゃがみ](views/distance-far492.png)|同じ床・倍率・並び。身長と肩・骨盤、脚の肉付き、遠景で落ちる顔の情報を確認。|
|4|[男性の座位](views/bends-Mbase544.png)・[女性の座位](views/bends-Fbase544.png)・[皮膚の診断表示](views/skin-F.png)|膝の3列図は左が保存形、中央と右は改善が確認できず採用しなかった試行。|
|5|[判定と修正履歴](verification.md)・[先行試験](stage1.md)・[解剖上の判断](anatomy.md)・[軽量化の実測](runtime.md)|見た目、反復性、接触・支持、個人差、実行負荷の判定を分けている。|

## 編集原本と操作

[男性原本](HL-00_r13_M.blend) ／ [女性原本](HL-00_r13_F.blend) ／ [男性比較20体](HL-00_r13_variants_M.blend) ／ [女性比較20体](HL-00_r13_variants_F.blend)

Blender 4.4.0 で **一体ずつ** 開く。標準のF1は安静。00が生成外皮、01〜07は編集用の立体、08は基準点。再生は00を表示。各351キーを別プロセスで照合した。編集原本は安静の内部立体と動作を焼き込んだ外皮を併存させたもの。再生成スクリプトを実行すると静止プレビューができる。動作を新しい体格に反映する際は再計算が必要。

[操作と再生成手順](reproduce.md) ／ [補助コード](tools/) ／ [ファイルのSHA-256](data/masters.json) ／ [試験前の条件](protocol.md) ／ [負荷の条件](load-protocol.md)

## 動画の見どころ

7本とも無音。01は上段男性・下段女性、左r12・右r13の肩試作。02〜05・07は左男性、右女性。06は同じ女性の速度違い。原本の各試験は独立し、動画では試験間の空きコマを省いた。

|動画|秒数・確認内容|
|---|---|
|[01　肩・胸と挙上](motion/01-shoulder.mp4)|0.0→1.0→2.3→3.9秒。停止から挙上、肩先と脇、復帰。限界試験の正確なF116は [男](views/arm-M-116-25.png)・[女](views/arm-F-116-25.png)。|
|[02　顔](motion/02-face.mp4)|0.4秒の笑い、1.2秒の瞬き、1.9秒の開口、2.9〜3.2秒の組み合わせ、3.8秒の復帰。|
|[03　手](motion/03-hands.mp4)|0.9秒の拳、2.2秒のつまみ、3.8／5.4秒の径違い、6.4〜8.2秒の移動と解放。[反対側を含む寄り](views/hand-F-308.png)。|
|[04　支持と曲げ](motion/04-support.mp4)|0.5／1.7秒で左右片足、2.9秒に前屈とひねり、4.1秒にしゃがみ。|
|[05　立ち座り](motion/05-seat.mp4)|1.1〜1.3秒の座面接触、2.2〜2.7秒の前傾と離座、4.3秒の立位。膝裏と腹部も確認。|
|[06　呼吸と遅れ](motion/06-response.mp4)|左は低速、右は速め。2.2秒から立ち上がり、右3.4秒、左4.3秒で停止、5.1秒まで。小変位は [再計算値](data/Fbase-replay.csv) と併読。|
|[07　固定棚](motion/07-reach.mp4)|1.2〜1.7秒で棚の下から目標に接近、2.9秒で戻る。[原本・近・遠の比較](views/lod-M-768.png)。129°試験と別。|

[画像278枚と動画全344フレームの復号台帳](data/media.csv)。形式を開けたことと見た目の判定は別。iPhone実機は未確認。

## 無記名の比較と数値

先に [身長](views/set-M01-0.png)、[脚長比](views/set-F02-90.png)、[骨格](views/set-M03-0.png)、[上半身と脂肪](views/set-F04-0.png)、[大腿と配分](views/set-M05-0.png)、[顔](views/set-F07-42.png)、[鼻](views/set-M08-90.png)、[腕長と骨盤幅](views/set-F12-0.png) を見る。次に [全24組の列順・変更値・支点幅](inputs.md) と照合する。F12の腕長は区別できたが、標準と骨盤幅単独は読み違えた。

- [入力と各支点](data/inputs.json)・[採寸](data/measures.csv)・[単独変更の影響範囲](data/independence.csv)・[6体の動作集計](data/checks.csv)・[判定時刻と交差](data/checked-frames.csv)
- [男性の再生成](data/adultMbase-edit.json)・[女性の再生成](data/adultFbase-edit.json)・[男性の再読込](data/adultMbase-open.json)・[女性の再読込](data/adultFbase-open.json)
- [外形のみの軽量版](runtime/)・[出力台帳](data/buffers.csv)・[近景16体の描画例](views/bench-near.png)・[同期更新の実測](data/load.csv)・[先読み更新の実測](data/load-prepared.csv)

## 保存点と再開

保存先は codex/hl-00-review の docs/design/reviews/HL-00/r13/。開始時は未コミット差分と後続版なし。旧版には書き込んでいない。

|保存内容|完全SHA|
|---|---|
|比較元r12の制作点|92b128f52a305f5fe141124a4ce1679e2c758fc2|
|開始時HEAD|584283239e2d72f0635999bece36060b4bd5a837|
|条件固定|07a7766e502fdea73bc748e8fdbdc07359195a7b|
|先行試験|b0ae525937d586d1b93cd149d5561baf85fb71dd|
|全身の初期保存|dc2ffc2749eae1ca9967d3fb4efb63229141b5cd|
|男女原本・比較原本|81df64a3d8e14c5fc4e9f99e7f686e3e0e235a03|
|検査・書き出し・負荷|99b294f1ca04bb9de4e66a67762a52a1c85ddeeb|
|最終成果物・媒体照合|361747f666f57b4630d27f0ba07eaaa50fbe689d|

この索引だけを追加したコミットの完全SHAは、このフォルダで `git log -1 --format=%H -- README.md` から取得できる。

次はF544の膝を、膝蓋骨の滑走と大腿・下腿の接近から組み直す。胸の外側と脇はF1・90・116で先に静止の組織境界と挙上拘束の寄与を分ける。その後、眼瞼閉鎖と開口、配分差を再検証する。軽量版は同期差し替えの超過を避けるため事前生成と先読みを分離し、実行環境が整ってからゲーム本体で測る。
