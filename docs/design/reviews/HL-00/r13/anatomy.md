# 内部の立体と外形を対応させる

[男性の層表示](views/layers-M.png)・[女性の層表示](views/layers-F.png) は左から骨の目印、筋・腱を追加、軟部と脂肪を追加、生成後の皮膚。断面は [大胸筋の編集前後](views/section.png) に示した。各立体は占有域の近似で、筋肉間の重複を許す。骨格単体には省略部分がある。骨と筋を動的に解剖しても正しく見える医療模型の精度は求めていない。

## 参照から形と試験への対応

|参照した関係|原本のどこに反映したか|確認点と限界|
|---|---|---|
|[OpenStax 11.5](https://openstax.org/books/anatomy-and-physiology/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs) の肩甲帯と上腕、[胸鎖関節](https://www.ncbi.nlm.nih.gov/books/NBK537258/) の配置|胸骨側から鎖骨を外上方へ置き、肩甲骨は胸郭後外側へ。Pectoralis は胸骨側の広い筋腹から上腕側の停止に向けて絞る。Deltoid を肩峰近くから上腕に渡し、後側の腱板と広背筋を別にした|肩高から65・155 mm下の断面、F90・116の前後。鎖骨と肩甲骨の動きは肩支点の変位と皮膚の拘束で近似。骨の個別運動を撮影・同定していない|
|[胸郭形状の研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC5980468/) と [乳房の筋膜・付着域](https://pmc.ncbi.nlm.nih.gov/articles/PMC6211786/)|Costal cage は高さ別の幅と深さの表を男女別に持つ。女性は Mammary body と Superficial breast を分け、大胸筋上を覆う上方と腋側へ幅を残す。下縁まで硬い境界で区切らない|[同一胸郭の比較](views/sizes-F-40.png)。bust と local と fat は別の入力。下縁の具体的な深さ、左右の間隔は試作仮説で、研究からの推定値ではない|
|[腹壁と胸郭](https://openstax.org/books/anatomy-and-physiology/pages/11-4-axial-muscles-of-the-abdominal-wall-and-thorax) と [脂肪分布の個人差](https://pmc.ncbi.nlm.nih.gov/articles/PMC4326001/)|脊柱と骨盤に対して腹腔の容積を確保し、腹直筋・腹斜筋等の外側境界を一つの腹壁で近似。腰周囲、上腕、大腿に脂肪の領域を設けた|F468の前傾・ひねりとF544の圧縮、比較04・05・10。総量は入力上の制約。重なった立体の体積を足して脂肪質量とはしない|
|[頭蓋](https://openstax.org/books/anatomy-and-physiology-2e/pages/7-2-the-skull)、[顔面の筋](https://www.ncbi.nlm.nih.gov/sites/books/NBK493209/)、[眼部](https://www.ncbi.nlm.nih.gov/books/NBK482428/)|脳頭蓋、上顎、頬骨、下顎と下顎枝、咬筋、頬の脂肪を分離。眼窩用の空間に眼球を置き上・下眼瞼を周囲に沿わせる。頬骨筋の引き上げ方向を笑いの頬・口角と下眼瞼に反映|F158、174、208、214と復帰226。形の個性と一時的な動きを分けた。眼球は皮膚抽出時の支持体で、眼球回転や涙液膜は扱わない|
|[鼻の骨・軟骨](https://www.ncbi.nlm.nih.gov/books/NBK532870/figure/article-25990.image.f1/) と [外耳](https://www.ncbi.nlm.nih.gov/books/NBK470359/)|鼻根・中隔・鼻尖と鼻翼を別立体にし鼻孔をくり抜く。耳の支持板と耳根、耳垂、耳甲介の凹みを分割。上下歯列と口腔、舌は別系統|比較07・08、正面・横・後方。鼻変更の顎への影響を独立に測る。耳の溝、歯並び、口腔の深さは簡略|
|[手の構造](https://www.ncbi.nlm.nih.gov/sites/books/NBK537229/)|橈尺骨から手根へつなぎ、中手骨・指骨と掌側の軟部を別にした。母指球側から親指を対向させ、他の指を掌側に曲げる|F276、308、340。指先だけの点接触を前提にしない。腱の滑車や接触圧の計算は含まない|
|[骨盤と下肢](https://openstax.org/books/anatomy-and-physiology-2e/pages/11-6-appendicular-muscles-of-the-pelvic-girdle-and-lower-limbs)|腸骨から大転子側の中臀筋と後側の大臀筋、大腿前後の筋腹、膝蓋骨・腱、下腿三頭筋からアキレス腱と踵、踵の軟部から前足部までを配置|F420・444、492、544・554。支持面と外形を見る。足根骨の全関節、足底圧、摩擦、筋力はモデル化していない|

## 仮説と境界

具体的な寸法、左右差、脂肪係数、組織をつなぐ距離、皮膚相当の厚み、重み・減衰・可動量は制作側のパラメータ。標本平均を男女の必要条件には使わない。男女別の寸法表は今回の成人2人の初期値であり、操作の意味と座標を共通にしている。発育・加齢・例外的な体形や疾患は未検証。身体情報とキャラクターのゲーム内能力は対応づけていない。

[上体](tools/torso.py)・[頭部](tools/head.py)・[下半身](tools/lower.py)・[手](tools/hands.py) が編集立体を定義し、[構成](tools/whole.py)・[距離場](tools/field.py)・[断面展開](tools/envelope.c) で接続する。静止外形の生成に旧版の皮膚は使わない。動作は生成した外形に対する変形で、毎コマの内部組織の再生成はしない。
