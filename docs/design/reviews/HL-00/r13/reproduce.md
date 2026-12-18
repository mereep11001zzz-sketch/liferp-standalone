# 開く・編集する・再生成する

## このフォルダを開く

Windows、Blender 4.4.0 で確認。常に男性と女性は別々に開く。レビュー用の再生には追加アドオンもPythonの実行も不要。ファイル移動時は tools を原本の隣に置く。先行版だけは pilot の一つ上に置く。いずれも編集の前に別名保存する。

1. [M](HL-00_r13_M.blend) または [F](HL-00_r13_F.blend) を開き、フレーム1で Skin を表示。アウトライナーで 00 を非表示にし、モニターのアイコンで 01 骨、02 筋、03 脂肪、04 軟部、05 空隙、06 歯列・歯ぐき・舌、07 腱、08 支点を切り替える。モニターが見えなければアウトライナーのフィルターで表示する。立体数には空隙や口内も含む。
2. 再生時は00だけを表示。20 fps、原則2フレームおきの収録で線形補間。各試験は独立。[制御値](data/Fbase-commands.json) と [計算した支点等](data/Fbase-trace.json) はファイル内の Pose inputs.json と Captured anchors.json にも格納。内部立体と支点表示は安静時の編集資料で、再生で動くのは生成外皮と試験物。骨ごとに操作する本番用アーマチュアは入れていない。
3. 一時停止で形を試すには F1 で形状キーのアニメーションを一時ミュートして Pose 158 などを0→1→0とし、再生前にミュートを戻す。キーを加算した任意の組み合わせに衝突予防はない。汎用ポーズの再計算は [制御手順](tools/takes.py) の pose、track から行う。履歴のある立ち座りは F510 または630 で初期化し順送りする。
4. [男性の比較原本](HL-00_r13_variants_M.blend)・[女性の比較原本](HL-00_r13_variants_F.blend) は各20の生成済みの皮膚を5列で配置。比較用で内部立体の重複を省いた。A、B は形状キーを一つずつ試せる。カスタムプロパティは生成条件の記録で、変更だけでは外形は再計算されない。

## 立体からの再生成

- F1の左大胸筋 Pectoralis.L のような内部オブジェクトの一部を編集モードで移動する。メッシュの頂点順、輪の数、軸方向の順序、各輪が中心から放射状に一周する関係を維持する。部位別の blend_mm が接続幅、cover_mm が被覆、op は合成／空隙／別体の種別。支点のエンプティは寸法確認用。支点で全体を再配置するときは後述の数値入力を変える。
- オブジェクトモードに戻り、テキストエディターで **01 Regenerate.py** を選択してスクリプトを実行。原本の実頂点を読み、ローカルの Python を子プロセスとして起動する。新しい Generated preview が追加され、元の Skin は非表示になる。複数回試すときは前のプレビューを非表示にする。再生にはプレビューを隠し Skin を再表示。静止原本を再生成すると頂点数が変わるため、旧キーをそのまま移植できない。
- 検証は [open.py](tools/open.py) で左胸筋の各輪の前後径だけを1.51倍にし、立体を読み出し、編集を戻して再度読み出した。[compare.py](tools/compare.py) は各入力から再抽出し、元の頂点からの最近点距離で測る。併せて男女とも埋込みスクリプトを別プロセスで実行した。Windowsの一時ファイル解放失敗を修正後、M 399,355頂点・F 377,007頂点で正常終了。
- 成形は閉じた断面列を個別に評価し、混合距離と被覆に応じて距離場を合成、鼻孔・口腔等を減算する。肩帯、股、膝、足首では接続部の距離場に局所的な張力の近似を置く。指間や口裂は別の格子間隔を使う。外形は等値面抽出後に動作用に約22.8万三角形へ縮約。形状の更新時だけ生成し、ゲーム側では再実行しない。

## バッチの環境とコマンド

PowerShell 7 を r13 で実行。既存PCでは TEMP 内の既設の分離ライブラリを利用。過去の版からモデルや変形を読み込む必要はない。再構築には Windows x64 の py -3.12 と tools/env13.dll が必要。別環境で依存ライブラリがない場合は独立した tools/pydeps に以下を用意する。Blender 自身の Python の置き換えは不要。

```powershell
py -3.12 -m pip install --target ./tools/pydeps numpy==2.5.5 scipy==1.18.1 scikit-image==0.26.0 fast-simplification==0.2.0 trimesh==5.2.5 moderngl==5.13.0 glcontext==3.2.0 psutil==7.2.2
```

[DLLのソース](tools/envelope.c) を再ビルドする場合は Zig 0.13.0 の zig cc -shared -O3 -ffast-math を使用。別名・別フォルダに出力し、比較用の元ファイルを残す。計算環境が異なると頂点配列や縮約結果が変わり得る。

```powershell
# 受け取り検査。常に新規の保存先を使う
pwsh -NoProfile -File ./tools/rebuild.ps1 -Person M -CheckOnly -Destination "$env:TEMP/HL13-open-M"
pwsh -NoProfile -File ./tools/rebuild.ps1 -Person F -CheckOnly -Destination "$env:TEMP/HL13-open-F"
# 男女の一方を入力表から新規に生成し、動作、再読込、軽量出力まで処理
pwsh -NoProfile -File ./tools/rebuild.ps1 -Person F -Destination "$env:TEMP/HL13-new-F"
```

[スクリプト](tools/rebuild.ps1) は新しいフォルダに tools のソース類を複製する。別途導入した pydeps を使うときは元の tools/pydeps を残す。CheckOnly を男女で通した。全再構築の各工程は下記の順で個別に実行した。一括コマンドとして全行を再実行する検査は未実施。初期版比較を再現する場合だけ r12 の男女 blend が必要。腕の指示値は r12/data/M または F/kinematics.json を読む。

## 再開用の工程表

環境変数 HL13 は新しい保存先、HLW はその work、HL12 は参照用 r12、HLFF はFFmpegの実行ファイル。上記スクリプト内でパス設定を確認できる。Python は py -3.12、Blender は --factory-startup -b と --python-exit-code 1 を使い、-P の後にスクリプト、-- の後に引数を置く。生成先は既存ファイルのないフォルダにする。

|作業|順序と引数|
|---|---|
|先行試験|plans.py 3 chest M F Mu Fu Mf Ff Md Fd Fs Fl → early.py M F → Blender gate.py。native.py の引数は chest 3 M または F。旧版比較用に r12 を開き old.py を実行。pilot.py → Blender plates.py の JOB=pilot。断面は open.py と compare.py の後 section.py → section.ps1。|
|全身の入力|produce.py 3.8 adult Mbase Fbase → cases13.py all → cases13.py sum。各人物の表は [cases13.py](tools/cases13.py)。身長等は [torso.py](tools/torso.py) の defaults からの差分。単独体を追加する場合は samples に別名を追加する。base は生成済みの高密度面を読む。measures.csv の base の generate_s は再読込込みの準備時間。新規生成実測は M 20.321秒、F 21.079秒。|
|動きと原本|takes.py Mbase、takes.py Fbase、複合は takes.py MA compound 等。Blender checkmotion.py に各ID。native.py adult 3.8 Mbase、Fbase を個別に実行。比較原本は catalog.py M、F。保存した原本で open.py、外部Pythonで compare.py Mbase adult 3.8。history.py は基準男女の速度別再生。|
|画像・動画|blind.py → JOB=sets、review.py → JOB=still と films、それぞれ Blender plates.py。review.py encode で02〜07を圧縮。01は movie.py → JOB=movie で男女各40枚、男女を縦に積んで10 fps、H.264 yuv420p。無記名の順序を揃えるには data/order.json と blind.json を新しい保存先に先にコピーする。|
|軽量版|再読込した標準原本で extract.py。export13.py → Blender guard.py → Blender lodQA.py の各引数に Mbase Fbase MA MB FA FB。lodGap.py → ledger.py。additional.py → JOB=extra-plates。動作の数値は最新の再検査を用いる。既存版での顔・棚だけの再検査は環境変数 FACIAL、HIGH をそれぞれ単独で1として checkmotion.py を実行した。|
|計測・検品|loadtest.py と loadtest.py --prepared。media.ps1 は views と motion の復号検査。別出力先で計測し、ログを本版に混ぜない。|

保存済み原本の再生・静止再生成から再開できる。膝の追加2案は [bends.py](tools/bends.py) で別画像にのみ出力し、保存した姿勢を変えていない。
