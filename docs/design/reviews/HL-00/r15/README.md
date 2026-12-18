# LIVS ｜ ヒトリヴ HL-00 r15

**画像　[腹](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/views/F-bare42.png)　[胸・肩](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/views/Fchest5-42.png)　[顔](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/views/Mhead5-42.png)　[全身](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/views/Fall1-0.png)**

**動画　[腹](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/abdomen.mp4)　[胸・肩](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/chest.mp4)　[顔](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/face.mp4)　[全身](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/whole.mp4)**

[全成果物の索引](review/INDEX.md) · [Blender原本2件](review/masters.md) · [判定台帳](verification.md) · [再現手順](reproduce.md)

**全身の内部審査は未達です。** 男女別の骨・筋腱・軟部を制作しました。腹部中央と眼瞼の縁のみ、局所の外皮を生成して確認しました。胸や膝、顔全体を覆った完成素体はありません。正式採用は保留です。

## まず見るところ

1. [腹の無記名比較](views/M-bare0.png)で筋腹と被覆の違いを見てから、[女性の側面](views/F-bare86.png)と[腹部の断面](views/F-abdominal.png)を照合してください。動画は0秒の正面から2秒で側面へ回します。静止画の左から筋量小・下腹配分・筋量大・厚い被覆。動画の左から筋量大・下腹配分・厚い被覆です。
2. [胸の4条件](views/root1-42.png)と[挙上](views/root116-42.png)。動画は0.9〜1.2秒でF90の筋、3.1〜3.4秒でF116の脂肪と軟部。脇の張りが残ります。
3. [まぶたの縮約比較](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/lids.mp4)の1.2秒と2.9秒で通常と笑顔併用の閉鎖、3.5秒で再開眼を見ます。[顎の側面](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/mouth.mp4)は1.9秒で開口、3.8秒で復帰。顔動画も同じ時刻です。
4. [膝](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15/motion/knee.mp4)の0.9秒でしゃがみの骨、3.1秒で座位の筋と腱。[膝の矢状断](views/M-sagittal.png)で前後を確認できます。全身動画は0.9秒で片側支持、3.1秒でしゃがみ、5.3秒で座位。戻りは収録標本の逆順です。

## 内部を順に比較する

基準の2列画像は左がr14、右がr15。断面の上下段は上がr14、下がr15。動作は新しい内部のみで、左が男性、右が女性です。眼瞼の3列は女性の高密度・中・低です。

|部位|骨と歯列|筋と腱まで|脂肪と軟部まで|断面|
|---|---|---|---|---|
|頭部|[前](views/Fhead1-0.png)|[斜め](views/Fhead3-42.png)|[横](views/Fhead5-90.png)|[眼窩](views/F-section-skull.png)|
|胸郭|[前](views/Mchest1-0.png)|[斜め](views/Mchest3-42.png)|[横](views/Mchest5-90.png)|[肋骨](views/M-section-ribs.png)|
|腹壁|[前](views/Mbelly1-0.png)|[前](views/Mbelly3-0.png)|[斜め](views/Mbelly5-42.png)|[腹直筋](views/M-section-abd.png)|
|骨盤・脚|[前](views/Flegs1-0.png)|[斜め](views/Flegs3-42.png)|[横](views/Flegs5-90.png)|[骨盤](views/F-section-pelvis.png)・[大腿](views/F-section-leg.png)|
|男性全身|[前](views/Mall1-0.png)|[前](views/Mall3-0.png)|[斜め](views/Mall5-42.png)|[膝](views/M-sagittal.png)|
|女性全身|[前](views/Fall1-0.png)|[前](views/Fall3-0.png)|[斜め](views/Fall5-42.png)|[膝](views/F-sagittal.png)|

[根拠と対応部位](anatomy.md) · [外皮抽出前の関門](gate.md) · [入力と独立編集](data/separate.json) · [局所出力](exports) · [試行履歴](tests) · [未達と次の修正](verification.md)

次は肩鎖部の連動と筋から腋窩へ移る支持層、大腿の筋間中隔と膝裏の連続性を先に直します。全身の皮膚・体格や顔の識別・棚・把持・接地・ゲーム用全身出力・ゲーム実測・iPhone実機は未検証です。斜め前129°は未達のままです。

## 配布と再開

ブランチは `codex/hl-00-review`。[開始条件](protocol.md)の制作側と配布側は別履歴です。[初回原本](https://github.com/mereep11001zzz-sketch/livs/commit/eb14e04dd641f890119ab0faab742536690f23ea)で検出したF220の交差を[修正版](https://github.com/mereep11001zzz-sketch/livs/commit/1312c49b63fb9793d252e0cc3e893d4463028810)で解消しました。取得にはこのページの原本リンクを使ってください。

[成果物本体](https://github.com/mereep11001zzz-sketch/livs/tree/b9822d828ef5ddbaef2c6d66c793c36c881b831c/docs/design/reviews/HL-00/r15) `b9822d828ef5ddbaef2c6d66c793c36c881b831c`。294件、425,024,582 bytes。全件を別の取得先で照合し、Blender原本2件を再読込、画像200枚と動画7本の全313コマを復号しました。[各ファイルの固定URLとSHA-256](review/files.csv)・[再取得記録](review/receipt.json)。案内、受取記録、Git設定は本体件数の外です。
