# 無記名比較の照合用
先に画像だけを開き、その後で左・中・右と設定値を照合する。単位は mm。列の記号は比較原本のオブジェクト名。

|組|正面|横|後ろ寄り|左|中|右|
|---|---|---|---|---|---|---|
|F01|[図](views/set-F01-0.png)|[図](views/set-F01-90.png)|[図](views/set-F01-180.png)|Fshort|Ftall|Fbase|
|F02|[図](views/set-F02-0.png)|[図](views/set-F02-90.png)|[図](views/set-F02-180.png)|Flongleg|Ftorso|Fbase|
|F03|[図](views/set-F03-0.png)|[図](views/set-F03-90.png)|[図](views/set-F03-180.png)|Fbase|Fhip|Fframe|
|F04|[図](views/set-F04-0.png)|[図](views/set-F04-90.png)|[図](views/set-F04-180.png)|Fmuscle|Fbase|Ffat|
|F05|[図](views/set-F05-0.png)|[図](views/set-F05-90.png)|[図](views/set-F05-180.png)|Flegmuscle|Fdeposit|Fbase|
|F06|[図](views/set-F06-0.png)|[図](views/set-F06-90.png)|[図](views/set-F06-180.png)|Fbase|FA|FB|
|F07|[図](views/set-F07-0.png)|[図](views/set-F07-90.png)|[図](views/set-F07-155.png)|FQ|FP|Fbase|
|F08|[図](views/set-F08-0.png)|[図](views/set-F08-90.png)|[図](views/set-F08-155.png)|FP|Fbase|Fnose|
|F09|[図](views/set-F09-0.png)|[図](views/set-F09-90.png)|[図](views/set-F09-180.png)|Flegmuscle|Fmuscle|Fbase|
|F10|[図](views/set-F10-0.png)|[図](views/set-F10-90.png)|[図](views/set-F10-180.png)|Ffat|Fbase|Fdeposit|
|F11|[図](views/set-F11-0.png)|[図](views/set-F11-90.png)|[図](views/set-F11-180.png)|Fbase|Fdeep|Fspan|
|F12|[図](views/set-F12-0.png)|[図](views/set-F12-90.png)|[図](views/set-F12-180.png)|Fbase|Fforelimb|Fpelvis|
|M01|[図](views/set-M01-0.png)|[図](views/set-M01-90.png)|[図](views/set-M01-180.png)|Mbase|Mtall|Mshort|
|M02|[図](views/set-M02-0.png)|[図](views/set-M02-90.png)|[図](views/set-M02-180.png)|Mtorso|Mbase|Mlongleg|
|M03|[図](views/set-M03-0.png)|[図](views/set-M03-90.png)|[図](views/set-M03-180.png)|Mbase|Mhip|Mframe|
|M04|[図](views/set-M04-0.png)|[図](views/set-M04-90.png)|[図](views/set-M04-180.png)|Mfat|Mmuscle|Mbase|
|M05|[図](views/set-M05-0.png)|[図](views/set-M05-90.png)|[図](views/set-M05-180.png)|Mlegmuscle|Mdeposit|Mbase|
|M06|[図](views/set-M06-0.png)|[図](views/set-M06-90.png)|[図](views/set-M06-180.png)|Mbase|MA|MB|
|M07|[図](views/set-M07-0.png)|[図](views/set-M07-90.png)|[図](views/set-M07-155.png)|Mbase|MP|MQ|
|M08|[図](views/set-M08-0.png)|[図](views/set-M08-90.png)|[図](views/set-M08-155.png)|Mnose|Mbase|MP|
|M09|[図](views/set-M09-0.png)|[図](views/set-M09-90.png)|[図](views/set-M09-180.png)|Mbase|Mmuscle|Mlegmuscle|
|M10|[図](views/set-M10-0.png)|[図](views/set-M10-90.png)|[図](views/set-M10-180.png)|Mfat|Mdeposit|Mbase|
|M11|[図](views/set-M11-0.png)|[図](views/set-M11-90.png)|[図](views/set-M11-180.png)|Mdeep|Mbase|Mspan|
|M12|[図](views/set-M12-0.png)|[図](views/set-M12-90.png)|[図](views/set-M12-180.png)|Mbase|Mpelvis|Mforelimb|

各行に示さない入力は同性の base と同一。支点幅は外側の皮膚幅と区別する。骨長は支点間距離の和。足先、指先を含まない。

|人物|身長|左右肩支点幅|左右股支点幅|上肢|下肢|変えた値|
|---|---:|---:|---:|---:|---:|---|
|Mbase|1719.6|360.0|178.0|565.7|809.7||
|Mshort|1639.6|360.0|178.0|545.7|772.8|height:-80, leg:-37, arm:-21|
|Mtall|1799.6|360.0|178.0|585.7|847.6|height:80, leg:38, arm:21|
|Mlongleg|1719.6|360.0|178.0|565.7|857.6|leg:48|
|Mtorso|1719.6|360.0|178.0|565.7|761.8|leg:-48|
|Mframe|1719.6|392.0|163.0|565.7|810.1|span:32, rib:20, depth:16, pelvis:-15|
|Mhip|1719.6|336.0|202.0|565.7|809.3|span:-24, rib:-11, depth:-9, pelvis:24|
|Mmuscle|1719.6|360.0|178.0|565.7|809.7|upper:0.93|
|Mlegmuscle|1719.6|360.0|178.0|565.7|809.7|thigh:17.0|
|Mfat|1719.6|360.0|178.0|565.7|809.7|fat:1.62|
|Mdeposit|1719.6|360.0|178.0|565.7|809.7|dist:1.0|
|Mnose|1719.6|360.0|178.0|565.7|809.7|nose:3.5|
|MP|1719.6|360.0|178.0|565.7|809.7|eye:2.1, head:9, cheek:1.6, mouth:2.5, nose:-2.1, jaw:6, ear:2.1|
|MQ|1719.6|360.0|178.0|565.7|809.7|eye:-1.4, head:-7, cheek:-0.7, mouth:-1.9, nose:3.0, jaw:-6.0, ear:-1.7|
|MA|1656.6|382.0|184.0|553.3|780.6|eye:2.1, head:9, cheek:1.6, mouth:2.5, nose:-2.1, jaw:6, ear:2.1, height:-63, leg:-29, arm:-13, span:22, rib:13, pelvis:6, fat:1.15, upper:0.54, bias:0.21, bust:-0.45, habit:5|
|MB|1790.6|352.0|189.0|583.8|853.4|eye:-1.4, head:-7, cheek:-0.7, mouth:-1.9, nose:3.0, jaw:-6.0, ear:-1.7, height:71, leg:44, arm:19, span:-8, rib:-6, pelvis:11, depth:-6, fat:0.91, thigh:11.0, dist:-0.46, bias:-0.18, bust:0.47, habit:-4|
|Mspan|1719.6|386.0|178.0|565.7|809.7|span:26|
|Mdeep|1719.6|360.0|178.0|565.7|809.7|depth:15|
|Mpelvis|1719.6|360.0|199.0|565.7|809.3|pelvis:21|
|Mforelimb|1719.6|360.0|178.0|588.5|809.7|arm:24|
|Fbase|1622.6|306.0|198.0|527.0|760.2||
|Fshort|1542.6|306.0|198.0|507.1|723.2|height:-80, leg:-37, arm:-21|
|Ftall|1702.6|306.0|198.0|547.0|798.1|height:80, leg:38, arm:21|
|Flongleg|1622.6|306.0|198.0|527.0|808.1|leg:48|
|Ftorso|1622.6|306.0|198.0|527.0|712.3|leg:-48|
|Fframe|1622.6|338.0|183.0|527.0|760.3|span:32, rib:20, depth:16, pelvis:-15|
|Fhip|1622.6|282.0|222.0|527.0|760.1|span:-24, rib:-11, depth:-9, pelvis:24|
|Fmuscle|1622.6|306.0|198.0|527.0|760.2|upper:0.93|
|Flegmuscle|1622.6|306.0|198.0|527.0|760.2|thigh:17.0|
|Ffat|1622.6|306.0|198.0|527.0|760.2|fat:1.62|
|Fdeposit|1622.6|306.0|198.0|527.0|760.2|dist:1.0|
|Fnose|1622.6|306.0|198.0|527.0|760.2|nose:3.5|
|FP|1622.6|306.0|198.0|527.0|760.2|eye:2.1, head:9, cheek:1.6, mouth:2.5, nose:-2.1, jaw:6, ear:2.1|
|FQ|1622.6|306.0|198.0|527.0|760.2|eye:-1.4, head:-7, cheek:-0.7, mouth:-1.9, nose:3.0, jaw:-6.0, ear:-1.7|
|FA|1559.6|328.0|204.0|514.7|731.2|eye:2.1, head:9, cheek:1.6, mouth:2.5, nose:-2.1, jaw:6, ear:2.1, height:-63, leg:-29, arm:-13, span:22, rib:13, pelvis:6, fat:1.15, upper:0.54, bias:0.21, bust:-0.45, habit:5|
|FB|1693.6|298.0|209.0|545.0|804.0|eye:-1.4, head:-7, cheek:-0.7, mouth:-1.9, nose:3.0, jaw:-6.0, ear:-1.7, height:71, leg:44, arm:19, span:-8, rib:-6, pelvis:11, depth:-6, fat:0.91, thigh:11.0, dist:-0.46, bias:-0.18, bust:0.47, habit:-4|
|Fspan|1622.6|332.0|198.0|527.0|760.2|span:26|
|Fdeep|1622.6|306.0|198.0|527.0|760.2|depth:15|
|Fpelvis|1622.6|306.0|219.0|527.0|760.1|pelvis:21|
|Fforelimb|1622.6|306.0|198.0|549.8|760.2|arm:24|
