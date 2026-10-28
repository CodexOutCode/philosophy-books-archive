# 数字文本的版本误标风险｜Austria-Forum案例（2026-10-28）

## 为什么要保存这一失败案例

[Austria-Forum《Grundlegung》网页第14页](https://austria-forum.org/web-books/metaphysik00de1785isds/000014)的书目栏写“Datum 1785”、70页；但它并非1785年Hartknoch原书正文印页14，也不是可用来核原版字形的原始影像。第14页的网页配图是**现代排版**的文本页面，平台页号与原印本页号不是一套坐标。此处只能称“标注1785的现代重排文本”。

## 两个具体的版本指纹冲突

|验收位置|Orr的1785版逐行转录（D1）|Austria-Forum声称1785的正文|Orr的1786版与1786原版证据|推断|
|---|---|---|---|---|
|V-003｜原印页13 / AA4:399–400|“und er hängt also nicht …”，**未在此处**插入明确Maxime补语|网页第14页有“sondern in der Maxime, nach der sie beschlossen wird”|1786原印页13有该补语（D3-1786已核）|现代重排文字至少在此采用第二版特征|
|V-004｜原印页14 / AA4:400|“eine Wirkung meines Willens”|网页第15页有“eine Wirkung und nicht Tätigkeit eines Willens”|1786原印页14的“eine Wirkung und nicht Thätigkeit eines Willens”已D3-1786核|再次采用第二版特征，且现代化了拼写|

网页佐证：第14页 https://austria-forum.org/web-books/metaphysik00de1785isds/000014 ；第15页 https://austria-forum.org/web-books/metaphysik00de1785isds/000015 。1785数字转录证据：https://groundlaying.appspot.com/html/gms1785_table.html 。1786实际官方图像：https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf 。

“1785”很可能指**原作首次出版年份**而不是具体转录底本；未读取Austria-Forum编辑说明或完整书目，**不能指控网站蓄意误标，也不能声称其整篇文字全部取自1786原版**。目前可靠的结论仅为：**这一文本至少有两处采用1786特征，因此不能充当1785初版独立字形/异文见证。**

## 编校决策

- 将该资料列为 `edition_witness_status = excluded_for_1785_fingerprint`；可作为现代化转写或公开阅读线索，**不得计入V-003/004/009的1785影像D3、独立转录D1或初版读法统计**。
- 版本辨认采用“馆藏/出版年月 + 可读题名页/印页 + 已知异文指纹”至少三种交叉核查；年份、文件名、网页链接片段、PDF样式和页号单独都不够。
- 现代重排70页≠1785原印128页；网页图片是后排文字，**不属于Fraktur原印本影像**。
- 不修正项目的1785/1786正式异文，因为此处不是新发现的康德增删，而是第三方整理文本的来源风险。
- 1785原印页13、14、15、17尚未见实物图像。此项检验并**没有解决**双版原版校勘阻碍。

## 后续来源准入门

任何自称“1785”的新增来源，先检查V-003（Maxime补语）与V-004（Wirkung/Thätigkeit），后检查V-009（also/daher），必要时再对V-001/005。若含1786专属指纹则降为`edition_uncertain_or_later_reading`，经查明具体底本前不得进入主校勘层。
