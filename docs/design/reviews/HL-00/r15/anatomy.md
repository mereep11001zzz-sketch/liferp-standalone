# r15 ｜ 解剖との照合

[条件](protocol.md)・[外皮生成前の判断](gate.md)・[計測と失敗の記録](verification.md)

各2列の比較は左がr14、右がr15。断面は上段がr14、下段がr15。左から骨・歯列、筋と腱を追加、最後に脂肪・軟部を追加した。線は三角形を切った交線で、一部の接合部では領域が重なる。横断は上が前、右が本人の左。下端の棒は視野幅250 mm未満で10 mm、それ以外で50 mm。比較は資料の記述や図と同じ観察方向を選ぶ定性的なもの。被験者の画像との座標登録や、医療用途の精度検証はしていない。原図・第三者製モデルの転載はない。

## 頭部
- [OpenStax 7.2、頭蓋正面・側面](https://openstax.org/books/anatomy-and-physiology-2e/pages/7-2-the-skull)の眼窩縁、頬骨弓、上顎と歯列、下顎枝を[正面](views/Mhead1-0.png)・[側面](views/Fhead1-90.png)・[眼球高の断面](views/F-section-skull.png)で照合。眼窩を奥で狭まる壁にし、顎枝から下顎体へ湾曲させた。初回の[頭頂の段](views/second-Fhead1-42.png)は中心線に直交した断面の重なり。水平な高さごとの断面に替えた。[再確認](views/Fhead1-42.png)。頭蓋底と側頭部、耳の付着は単純化が残る。
- [Orbital Anatomy for the Surgeon の眼瞼と眼角腱](https://pmc.ncbi.nlm.nih.gov/articles/PMC3566239/)をもとに内外の眼角と上下の支持板を分けた。[瞬きの高速度撮影、図1と開閉の段階](https://pmc.ncbi.nlm.nih.gov/articles/PMC4043155/)にならって[正面](views/Feye5.png)で閉じ始め・閉鎖・開き始め・復帰を区別。上下両側を動かし、上側の移動を大きくした。39標本は試験速度。論文の瞬き時間を再現したものではない。
- [顔面筋の配置と口角](https://www.ncbi.nlm.nih.gov/books/NBK545169/)を[斜め](views/Mhead3-42.png)・[開口の側面](motion/mouth.mp4)で確認。頬骨から口角へ向けた筋束と頬の脂肪を動かし、開口では下顎と下顎側の歯列を共通の回転・並進で動かす。歯列は位置確認用で、咬合は未検証。鼻軟骨と外耳軟骨は支持の概形まで。

## 胸郭と肩
- [OpenStax 7.4 図7.32](https://openstax.org/books/anatomy-and-physiology/pages/7-4-the-thoracic-cage)の胸椎側から胸骨側への向きと、肋軟骨の付着先の違いを[正面](views/Mchest1-0.png)・[横](views/Fchest3-90.png)・[横断](views/F-section-ribs.png)で確認。12対を曲線化し、1〜7は胸骨、8〜10は肋骨弓側、11〜12は前方で遊離する設計。全ての椎間関節・軟骨端の接続は保証しない。
- [Ludewig ほか、上腕挙上中の肩甲帯の骨標識測定](https://pubmed.ncbi.nlm.nih.gov/19181982/)の鎖骨挙上、肩甲骨の上方回旋・後傾を[斜め前](views/Marm1.png)と[筋の追加](views/Marm3.png)で比較。胸鎖側を固定し鎖骨長を保って肩峰側を移す。肩甲骨と上腕骨の回転は別にした。全回転成分や個人の関節比を実測から復元していない。肩鎖部の差を [markers.csv](data/markers.csv) に残した。
- [大胸筋の起始と上腕骨停止](https://pmc.ncbi.nlm.nih.gov/articles/PMC3324242/)から鎖骨側と胸肋側の扇を区別し、上腕に近づくほど腱へ絞った。[乳房浅筋膜の解剖研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC6211786/)の前後の支持を参考に、筋面に沿う脂肪とそれ以外の軟部を別の断面列にした。[静止横](views/root1-90.png)・[前斜め](views/root1-42.png)・[挙上](views/root116-42.png)。旧案の直線的な端を弱めたが、脇の付着と厚みは不十分。

## 腹壁と下肢
- [OpenStax 11.4 図11.16](https://openstax.org/books/anatomy-and-physiology-2e/pages/11-4-axial-muscles-of-the-abdominal-wall-and-thorax)と[腹直筋超音波、解剖の節](https://pmc.ncbi.nlm.nih.gov/articles/PMC12487957/)を[正面](views/Mbelly3-0.png)・[腹壁横断](views/F-section-abd.png)で比較。腹横筋、斜筋、腱膜、白線の両側の筋腹を分け、恥骨から第5〜7肋軟骨方向へ接続。腱画は左右に少しずらした。全員を同じ分節とはしない。
- [腹部の浅層・深層脂肪の画像研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC3322677/)から高さ別の比較を採った。[2水準](views/M-abdominal.png)は骨盤基準から65.5、190.4 mm上。対象はモデル前面の移行。研究の患者の厚みや脊椎の対応位置を移植せず、深浅層を個別に定量していない。
- [OpenStax 8.4 図8.16](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-4-bones-of-the-lower-limb)の大腿骨頭、頸部、顆、膝蓋骨を[正面](views/Mlegs1-0.png)・[骨盤横断](views/M-section-pelvis.png)で確認。[膝蓋骨の生体動態、二方向透視と屈曲各角度](https://pmc.ncbi.nlm.nih.gov/articles/PMC3740383/)・[膝蓋大腿関節の滑走方向](https://pmc.ncbi.nlm.nih.gov/articles/PMC5095937/)に照らし[側面](views/Fknee1.png)と[屈曲断面](views/F-sagittal.png)で大腿骨と膝蓋骨を別に追った。膝前・後の接触圧、靱帯の拘束、実際の関節軟骨厚は未測定。
- [大腿中央の脂肪分布のMRI研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592416/)を参考に[中央横断](views/F-mass.png)で筋区画と皮下脂肪を分けた。外周はモデルの断面凸包。MRI像にある筋間脂肪まで再現していない。[上肢の骨と手根](https://openstax.org/books/anatomy-and-physiology/pages/8-2-bones-of-the-upper-limb)を[全身正面](views/Fall1-0.png)で確認。手と足は骨の配置と一部の支持組織までで、把持と足底全体の検査には不足がある。

図と論文は構成、走行方向、観察断面、検査項目の判断に使った。モデルの個々の位置、曲線、厚み、肉付き、男女の設定差、動作係数は明記した旧試験入力を除き、制作上の仮説。
