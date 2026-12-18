# 無記名の比較と対応表

先に各画像を開いて輪郭を比べる。正投影、共通床、同じ姿勢・照明・画素寸法で出力した。軸の識別は制作側の目視所見。第三者の盲検による正答率は測っていない。

|比較|正面 M / F|横 M / F|断面 M / F|
|---|---|---|---|
|A|[M](views/M-stature0.png)・[F](views/F-stature0.png)|[M](views/M-stature90.png)・[F](views/F-stature90.png)|—|
|B|[M](views/M-mass0.png)・[F](views/F-mass0.png)|[M](views/M-mass90.png)・[F](views/F-mass90.png)|—|
|C|[M](views/M-waist0.png)・[F](views/F-waist0.png)|[M](views/M-waist90.png)・[F](views/F-waist90.png)|[M](views/M-cut-waist.png)・[F](views/F-cut-waist.png)|
|D|[M](views/M-leg0.png)・[F](views/F-leg0.png)|[M](views/M-leg90.png)・[F](views/F-leg90.png)|[M](views/M-cut-leg.png)・[F](views/F-cut-leg.png)|
|E|[M](views/M-people0.png)・[F](views/F-people0.png)|[M](views/M-people90.png)・[F](views/F-people90.png)|—|
|F|[正面](views/F-chest0.png)・[斜め](views/F-chest40.png)|[側面](views/F-chest90.png)|[支持層](views/F-cut-bust.png)|

## 左から順に照合

- A は short、標準、tall、longleg。M は1694／1766／1844／1766 mm、F は1581／1653／1731／1653 mm。脚の基準差 −28、0、+51、+38 mm。腕は−22、0、+19、0 mm。同身長の比較は2列目と4列目。身長は明瞭、胴脚比は骨盤と手首の相対高で読む。
- B は build、標準、frame。左は骨格・被覆の設定を保ち上体筋1.8、大腿1.45、腹直筋1.48。右は筋量・被覆の設定を保ち肩幅+30、胸郭幅+18、深さ+14、骨盤幅−15 mm。肩の強さだけでは骨格と筋量を読み違えやすい。支点差は左0、右は最大15 mm。骨格変更に伴う表面積変化は許している。
- C は covered、low、lean。腹直筋1.48で共通。右の脂肪厚入力0.46を左で2.25に変更し、中央は同じ2.25で下方へ再分配。[横の寄りM](views/M-abs90.png)・[F](views/F-abs90.png)。左は筋の区切りが薄くなり中央の下腹は突出。皮膚が重力で垂れる現象は未検証。配分比較は骨盤高−70〜+345 mm、左右171 mm以内。被覆前の組織境界から皮下層までの体積を格子幅で重み付け。M 9123.64→9127.41、F 10190.18→10187.75 cm³。差は0.05%未満、支点差0。全身の脂肪質量や最終外形の体積ではない。
- D は fit、thigh、標準。左は局所被覆+5.6 mm、中央は大腿筋入力1.56。股と膝の中間の左脚を切り、凸包の周長で測定。最初の coat +10.6 mmは差が2%を超え不採用。変更後はM588.79対584.28、F603.26対601.11 mmで差は1%未満。断面では区画差を追えるが外形だけでの識別は未達。
- E は標準、mix、build。mix は身長−50、脚−34、腕−19、肩+19、骨盤+11 mm、上体筋1.35、腹直筋1.15、鼻1.4、被覆1.26。静止形状の探索用。動作を全例に保証しない。
- F は small、標準、large。胸郭と肩位置を固定し、支持域入力−0.87、0、+0.90と局所被覆−2、0、+2を組み合わせた。全身の被覆入力は1のまま。

[設定差](data/cases.json)・[支点と入力値](data/presets.json)・[外形と生成時間](data/compare.csv)。入力の筋厚は筋力へ変換していない。成人の限られた代表例のみ。成長、加齢、著しい左右差、病的変形、例外的な身体差は未検証。
