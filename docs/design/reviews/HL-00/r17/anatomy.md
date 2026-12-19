# 観察資料から試験まで

寸法は別々に定義した成人二人の制作値。研究の平均や単一の献体を全員の標準にしていない。数値・輪郭を転写せず、参照できた本文・抄録・図説明から、接続と検査の仮説を立てた。第三者の画像、モデル、動画は再配布していない。

|資料と着眼点|内部で変更したこと|実物による確認と限界|
|---|---|---|
|[男女の骨盤底3D教材](https://onlinelibrary.wiley.com/doi/full/10.1002/ca.23508) の会陰体と肛門挙筋群。[近位内転筋のMRI研究](https://esskajournals.onlinelibrary.wiley.com/doi/10.1007/s00167-020-06180-5) の恥骨前面と長内転筋腱の接続|骨盤底が脚の間まで延びないようにした。恥骨側の短い腱と、内転筋群、薄筋を別経路で配置。内側の筋膜と被覆は別の境界を持つ。後者は損傷例なので正常外形には使っていない。|[M内部](views/M-jointFocus.png)・[F内部](views/F-jointFocus.png)。H−160の閉路が2脚に分かれる。左右の筋束が実解剖と同じ張力・滑りを持つかは未確認。|
|[TUCH の自己接触制約](https://tuch.is.tue.mpg.de/) と [Elastic Implicit Skinning の等値面追跡](https://www.rodolphe-vaillant.fr/entry/59/elastic-implicit-skinning-a-robust-iso-surface-tracking-for-inte)|接触と融合を分ける。距離場の合成前後で正中を調べ、皮膚を毎コマ作り直さず同じ頂点を運ぶ。|[Mの新旧横断](views/M-bridgeCuts.png)・[F](views/F-bridgeCuts.png)。旧版に交差がなくても一枚の面が残るのを確認。両論文のソルバを移植したものではない。|
|[腋窩の超音波と壁の構成](https://link.springer.com/article/10.1186/s13244-023-01430-9)、[肩甲帯挙上の骨ピン計測](https://pmc.ncbi.nlm.nih.gov/articles/PMC2657311/)|胸側は大胸筋の上腕付着を前に保ち、背側は広背筋経路と大円筋に分けた。胸鎖、肩鎖、上腕の移動を連鎖させる。体幹と腕への表面距離を計算し、前後で違う範囲に回転を伝える。|[M](views/M-shoulderCuts.png)・[F](views/F-shoulderCuts.png)。同じ冠状面の旧版の張りが縮小。動的な転がりや両ひだの見え方は近似。実験の角度を一律に適用していない。|
|[乳房の浅筋膜系](https://pmc.ncbi.nlm.nih.gov/articles/PMC6211786/#F1) の浅・深層と胸壁の連続|支持域の傾き、胸壁上の開始点、上外側と下方への配分を別々に変えた。Mでも胸壁と筋束の設定を分ける。|[F横断](views/F-cut-bust.png)・[挙上時](views/F-support43f8.png)・[M](views/M-cuff.png)。大きい例の下側と上腕の移行には改善の余地。立位での検査に限る。|
|[目元3D計測の内外眼角・眼瞼縁](https://qims.amegroups.org/article/view/132908/html)、[鼻翼軟骨のMRI再構成](https://www.nature.com/articles/s41598-017-10602-9)、[顔面脂肪の区画](https://pubmed.ncbi.nlm.nih.gov/17519724/)|頭蓋と眼球別に眼角・上縁・下縁の標本を記録。歯列の奥行きと口角から唇の曲線を決めた。翼軟骨下の鼻孔を斜めに通し、頬骨側と鼻唇側の脂肪を分けた。|[M](views/M-head.png)・[F](views/F-head.png)・[独立操作](data/isolates.json)。隙間、眼球との距離、眼瞼同士の交差を分離。鼻翼の穴と口元の硬さは残る。測定集団の性差を固定値にしていない。|
|[Visible Human男女断面](https://www.nlm.nih.gov/research/visible/full_color_png.html) の胸・腹・下肢、[D-FAUSTの動的表面対応](https://dfaust.is.tuebingen.mpg.de/)|胸腔、腹腔、腹壁、臀筋とその表層、下腿の筋群とアキレス腱を分離。前腕・下腿の筋膜移行のみに範囲を設け、姿勢ごとに同じ辺を追う。|[M胸腹](views/M-cut-body.png)・[F](views/F-cut-body.png)・[辺長](data/strain.csv)。公開断面と研究の扱う動きの条件を参照。スキャンデータとの定量フィットはしていない。|

断面の白は外皮、淡黄は骨、赤は筋、青は支持組織、橙は局所脂肪。標準の黄線は被覆前の境界。sections.py の下の白棒は50 mm、前が図の下。支持組織の立体には切削用、位置確認用もある。モデルは筋膜まで排他的に分割した医学模型ではない。
