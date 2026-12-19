# 体格差を先に見る

画像には入力名を表示していない。識別の判定は制作側の目視による。第三者による盲検試験は未実施。

|組|男性|女性|
|---|---|---|
|A|[正面](views/M-stature0.png)・[横](views/M-stature90.png)|[正面](views/F-stature0.png)・[横](views/F-stature90.png)|
|B|[正面](views/M-mass0.png)・[横](views/M-mass90.png)|[正面](views/F-mass0.png)・[横](views/F-mass90.png)|
|C|[正面](views/M-local0.png)・[横](views/M-local90.png)|[正面](views/F-local0.png)・[横](views/F-local90.png)|
|D|[正面](views/M-waist0.png)・[横](views/M-waist90.png)|[正面](views/F-waist0.png)・[横](views/F-waist90.png)|
|E|[正面](views/M-leg0.png)・[横](views/M-leg90.png)|[正面](views/F-leg0.png)・[横](views/F-leg90.png)|
|F|[正面](views/M-people0.png)・[横](views/M-people90.png)|[正面](views/F-people0.png)・[横](views/F-people90.png)|
|G|[顔](views/M-landmark.png)|[顔](views/F-landmark.png)|
|H|[胸壁と筋](views/M-cuff.png)|[正面](views/F-chest0.png)・[横](views/F-chest90.png)・[斜め](views/F-chest40.png)|

<details>
<summary>左から順に入力と判定を開く</summary>

- A は短身、標準、長身、同身長で脚長。M 1694／1766／1844／1766、F 1581／1653／1731／1653 mm。脚の差−28／0／+51／+38 mm、腕は−22／0／+19／0 mm。身長は明瞭。脚長は2列目と4列目で股・膝と手首を照合すると分かる。
- B は筋量だけ、標準、骨格だけ。左の上体筋1.8、大腿1.45、腹直筋1.48。右の肩幅+30、胸郭幅+18、深さ+14、骨盤幅−15 mm。支点差は左0、右最大15 mm。肩の強さだけでは筋と骨格を読み違えやすい。
- C は上体筋1.84、標準、大腿筋1.56。支点、被覆設定、他の筋は共通。肩と上腕、太ももの前後で差が出る。上体だけの例は追加検査用で isolates.py から再生成する。筋力には変換しない。
- D は腹直筋1.48共通。被覆2.25、同じ総量で下腹へ配分、被覆0.46。支点変更0。右は筋の区切りが見え、左で薄れ、中央は下腹が前に出る。[M断面](views/M-cut-waist.png)・[F断面](views/F-cut-waist.png)。骨盤高−70〜+345 mm、左右171 mm以内で表層の処理前に格子幅を掛けて積分。M 9263.06→9263.63、F 10405.39→10407.03 cm³。1%以内。実質量や重力下の垂れは未検証。
- E は大腿被覆+5.6 mm、大腿筋1.56、標準。股・膝の中間高の左脚凸包周長はM561.26対557.15、F570.28対566.82 mmで差1%未満。[M断面](views/M-cut-leg.png)・[F断面](views/F-cut-leg.png)で追える差を外観だけで安定識別するには至らない。
- F は標準、複合、筋量だけ。中央は身長−50、脚−34、腕−19、肩+19、骨盤+11 mm、上体1.35、腹直筋1.15、鼻1.4、被覆1.26。静止だけの探索。
- G は上瞼と眼角、基準、口角幅。片側幅入力は左の眼+1.04 mm、右の口+1.47 mm。瞼の変更で口の頂点、口の変更で瞼の頂点は不動。接続縁のなじませに最大0.10 mm未満の周辺変位あり。画像上の差は小さく、別人としての識別を保証しない。
- H はFだけ小、基準、大。胸郭、肩、全身の被覆量を固定し支持域−0.87／0／+0.90、局所被覆−2／0／+2。基部の向きと下縁も動かした。[断面](views/F-cut-bust.png)・[挙上](views/F-support43f8.png)。外形の大きさは読める。支持層そのものの識別とは区別する。

</details>

[変更値](data/cases.json)・[支点と入力](data/presets.json)・[計測値](data/compare.csv)・[独立操作](data/isolates.json)。MとFの基準は代表的な二人。年齢変化、例外的な身体差、未試験の体型と姿勢の組み合わせは対象外。
