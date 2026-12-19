# LIVS ｜ HL-00 r18　成人素体の部分提出

[![MとFの皮膚つき全身、共通の床・縮尺・照明](views/overview.png)](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/overview.png)

**標準候補は不合格。** まず[男女4方向](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/four.png)と[肩の動画](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/shoulder.mp4)を見てください。標準体でも脇のひだが一枚に見え、目元と耳に硬さが残ります。脚長を変えたFでは右脇で面の交差も検出しました。作風比較・正式採用はしていません。

[全302件の固定リンク](review/INDEX.md) ・ [Blender 10件とSHA-256](review/masters.md) ・ [操作と再生成](reproduce.md) ・ [判定台帳](verification.md) ・ [取得結果](review/receipt.json)

|大判|M|F|
|---|---|---|
|正面|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-0.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-0.png)|
|横|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-90.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-90.png)|
|背面|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-180.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-180.png)|
|斜め|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-43.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-43.png)|
|顔4方向|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-portrait.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-portrait.png)|
|耳と付着|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-ear.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-ear.png)|
|r17 → r18|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-previous.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-previous.png)|
|斜光|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-relight.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-relight.png)|

旧新は各角度の左がr17、右がr18。実物を同じ正投影、倍率、照明、安静条件で再描画しました。関節位置・初期腕角は個体固有です。新規形状の入力に旧版の頂点は使っていません。

## 10 fps の短い動画

左M・右F。同時刻で比較できます。リンク先は無音のH.264です。

|動画|見る時刻|
|---|---|
|[腕の全景](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/reach.mp4) ・ [脇の寄り](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/shoulder.mp4)|0.0秒 安静、0.6秒 実測90°、1.1秒 M132°／F127°、1.9秒 復帰|
|[肘と前腕](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/flex.mp4)|0.8秒 屈肘、1.9秒 戻り、2.8秒 回旋、3.9秒 復帰|
|[固定球と指](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/grip.mp4)|0.4秒 接近、0.8〜1.1秒 握り、1.9秒 解放。球は固定で運搬なし|
|[顔](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/face.mp4)|0.3秒 閉瞼、1.3秒 笑顔と閉瞼、2.8秒 開口、3.9秒 復帰|
|[股と脚の全景](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/hips.mp4) ・ [屈伸の横](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/knees.mp4)|全景0.5秒 開脚、1.3秒 片脚挙上、2.8秒 屈伸。横は0.8秒に膝裏・踵|
|[体幹](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/motion/spine.mp4)|0.8秒 前屈、1.9秒 復帰|

## 同じ個体を内側から見る

骨格 → 筋腱を重ねた状態 → 局所脂肪・支持層を加えた状態 → 皮膚。橙は骨、赤は筋腱、青は支持、黄は局所脂肪、灰は外皮。浅層全体の厚みは断面で見ます。

[![Mの4層](views/M-layers.png)](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-layers.png)
[![Fの4層](views/F-layers.png)](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-layers.png)

|部位|M|F|
|---|---|---|
|頭・胸・腹・膝・足断面|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-cuts.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-cuts.png)|
|筋の付着と屈肘|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-drive-arm.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-drive-arm.png)|
|腹壁と前屈|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-drive-abdomen.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-drive-abdomen.png)|
|肩と挙上|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-drive-reach.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-drive-reach.png)|
|脇の後面|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-reach155.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-reach155.png)|
|股と膝|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-support0.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-support0.png)|
|手と固定球|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-sphere.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-sphere.png)|
|掌の層|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-inside-hand.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-inside-hand.png)|
|足の層|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-inside-foot.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-inside-foot.png)|
|無記名の6体|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-people0.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-people0.png)|
|上腕・腹の5条件|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-experiment.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-experiment.png)|
|制作・近景・遠景|[M](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/M-lod-joint.png)|[F](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/F-lod-joint.png)|

[無記名図の答えと数値](inputs.md) ・ [解剖の根拠](anatomy.md) ・ [初回ロード・描画計測](performance.md) ・ [全試験集計](data/summary.json)

## 次に直す箇所と取得記録

1. people F の Fzr だけを表示し F6 と F11 の本人右脇を確認。[90°](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/Fzr-risk6.png)・[高挙上](https://raw.githubusercontent.com/mereep11001zzz-sketch/livs/3a5aee347bf5988f009d95da85e970e1151b04e2/docs/design/reviews/HL-00/r18/views/Fzr-risk11.png)。微小な交差は[該当行](data/Fzr-test.csv)を併読。重みを変える2案では残ったため、次は腋窩の面の流れと胸背の付着域から見直します。
2. 目と頬、耳、膝裏と踵を改めて確認。遠景版は女性の局所最大誤差約24 mmも再検査が必要です。

起点 [r17](https://github.com/mereep11001zzz-sketch/livs/blob/e0bb1d9fa8c3beffa579c17bdb23b73ec2cc813d/docs/design/reviews/HL-00/r17/README.md) ・ [条件と両履歴](protocol.md)。制作途中の保存点 `053ac3e0412bd41bf43afbf3ebcdaadb2ce9b361`、[配布本体 `3a5aee347bf5988f009d95da85e970e1151b04e2`](https://github.com/mereep11001zzz-sketch/livs/commit/3a5aee347bf5988f009d95da85e970e1151b04e2)。配布先は codex/hl-00-review のみ。

固定本体から別ディレクトリに302件を取得し、サイズとSHA-256を全件照合。画像171枚、動画8本220フレームを再読込。Blender実体10件の30組で停止時の編集、復帰、逆順の評価記録が一致しました。総数には後続の案内・ハッシュ表とGit属性を含めていません。iPhone実機、ゲーム内の負荷、実荷重と摩擦は未検証です。
