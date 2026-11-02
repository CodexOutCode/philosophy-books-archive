# Agent B｜第二轮图像通道突破尝试与原印p84.6邻项复核

日期：2026-11-02；独立分支 `audit/agent-b-groundwork-1785-1786-print80-83-84-20261102`；**所有1785／1786原印p80／83／84的D3状态保持BLOCKED**。

## 1. 本轮实际再次访问的通道

|目标|访问过的入口|可得层级|结论|
|---|---|---|---|
|A1 1785 BSB|[官方书目](https://www.digitale-sammlungen.de/en/details/bsb10926990)；[Presentation API manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)|书目可独立确认馆藏号Res/Ph.pr.705、对象号、152 scans。当前环境manifest读取失败|A1 p80／83／84 **BLOCKED**；不猜单幅image ID，绝无A1 D3|
|A2 1786 Paderborn|[馆藏](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)；[总IIIF manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)|总manifest真实JSON可读，可见第二节Range与按序Canvas；**未读取这些Canvas的像素**|A2 p80／83／84 **BLOCKED**|
|A2 1786第二节|[分章PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf)|服务端拒绝（18,941,157字节，超出当前网页PDF抓取限额）|**没有页图截图**|
|A2 1786全册|[整册PDF](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf)|服务端拒绝（40,025,253字节，超限）；之前的文字检索层不是图片|**没有页图截图**|
|A2 1786单页|[Canvas p80候选](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)、[p83](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079005)、[p84](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079006)、[p80 zoom](https://digital.ub.uni-paderborn.de/eab/content/zoom/8079002)|Canvas/zoom均不能在本次环境交付可读图像|**仅总manifest序列定位，不是实看印页**|
|容器直连|requests实际访问BSB、Paderborn、Internet Archive|各自域名DNS NameResolutionError|不能据此下载后离线截图|

上面三个Paderborn Canvas从第二节Range的 **p25→ID8078947** 等间距推算而来：p80→8079002、p83→8079005、p84→8079006。此为**候选定位**；未直接目视其版心页码，无权从此“确认逐字印文”。

## 2. 替代藏本核查与防错版追踪

|候选|真实识别到的元数据|可以用于什么|不可宣称|
|---|---|---|---|
|[根特大学/Google Books f3MPAAAAQAAJ](https://books.google.com/books/about/Grundlegung_zur_Metaphysik_der_Sitten.html?id=f3MPAAAAQAAJ)|Hartknoch，1785，128页；Ghent University，2008年数字化|独立馆藏线索|不能宣称p80、83、84影像可读；不能混同BSB持有的实物|
|[纽约公共图书馆/Google Books sVoNAAAAYAAJ](https://books.google.com/books/about/Grundlegung_zur_Metaphysik_der_Sitten.html?id=sVoNAAAAYAAJ)|Hartknoch，1785，128页；NYPL，2007年数字化|第二条独立馆藏线索（仓库旧档已有）|不可凭Full view/目录声称目标页已目视|
|[Internet Archive/NYPL grundlegungzurm00vorlgoog](https://archive.org/details/grundlegungzurm00vorlgoog)|项目既有A1馆藏候选|尝试另一扫描链|目标PDF下载本次失败，不能升级|
|[Open Library/IA grundlegungzurm01kantgoog](https://openlibrary.org/books/OL20439612M/Grundlegung_zur_Metaphysik_der_Sitten)|登记为1786、Hartknoch、128页，IA ID `grundlegungzurm01kantgoog`|**本轮增补的1786第二版替代书目候选**；须以后确认题名页与目录连续性|本轮IA PDF入口未能下载；不能宣称其与Paderborn是同一册，更不能宣称已读p80|
|[Goettingen PPN671877194](https://gdz.sub.uni-goettingen.de/id/PPN671877194)|馆方年份**1797**|错误版本排除测试|不能代替1785/1786|
|[ETH e-rara-25009](https://www.e-rara.ch/zut/doi/10.3931/e-rara-25009)|题名页/官方目录属**1792第三版**|最多作额外后期排印对照|不能代替A1/A2|
|[Wikimedia Commons IA 10042443bsb PDF](https://commons.wikimedia.org/wiki/File:Grundlegung_zur_Metaphysik_der_Sitten_(IA_10042443bsb).pdf)|**1794**，BSB Ph.pr.1398 v|后期对照文献|不得因Fraktur外观相近改称初版|
|[Wikimedia Commons AA 1903 PDF](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_4_-_Grundlegung_zur_Metaphysik_der_Sitten.pdf)|**1903学院版**，虽作品索引写1785|AA侧编辑见证|不得当作1785原印|

独立目录记录之间不能自动视作作者早版**图文异文的独立确认**；它们只是独立保存链路的候选。

## 3. 核对一个邻项：原印p84.6，初版的`auch`在二版被删

直接重核[Orr分版异文#118](https://groundlaying.appspot.com/html/diffNotes.html)（**数字转录D1，非原印图像**）：

- **A1 1785 p84.6**：`nach Gesetzen auch äusserlich genöthigter wirkenden Ur-`
- **A2 1786 p84.6**：`nur nach Gesetzen äußerlich genöthigter wirkenden Ur-`
- **1786v同A2**。该项p84位于"目的王国与自然王国"的比较句，区别包括初版副词`auch`有无，另有由上下行排版造成的行首`nur`位置变化。不能将这一行的行首不一致当成单独删除了`nur`。AA4:438.25 `diese nur nach Gesetzen äußerlich genöthigter wirkenden Ursachen`与A2句法一致，但**AA只提供1903文本见证**。

**审计决定：p84.6是与p84.13的`aller/allen`不同的真正A1/A2差别（仍仅D1）**；存为本分支的独立邻项 `B-84-AUCH-D1`，不修改PR#38原九条V，不冒充新增D3。这里的"删`auch`"只报告数字转录所述差异，具体版次图像仍须验证。

## 4. 两类“独立性”分开

1. **馆藏独立**：BSB、Ghent、NYPL、Paderborn、可能的IA Google扫描有不同书目来源；并不保证文字辨识已经独立。
2. **逐字校读独立**：本轮可访问原始图片**0页**；四处主异文和新增p84.6仍以Orr数字转录为主，AA是不同编辑文本而非另一位对A1/A2原印的独立目视校读者。

因此不能把"五条D1记录"说成"五条双版D3异文验证"，更不能把PR#51提Ready或合并到主研究成果中。

## 5. 下一次实物图像成功时按此验收

- 先显示馆藏题名页/版别，保存同一实物链、印页号、目标单页图像的真实URI与日期。
- 分别看A1/A2 p80.2–3、p80.7、p80.14、p83.23、p84.6、p84.13；看清Fraktur字形、换行与前后句；**禁止把数字转录/OCR作为截图替身**。
- 独立核读结果必须可被另一位编辑重复查看，记录读法、图片像素链接、审读状态；无法辨字则标`BLOCKED_GLYPH`。
- 仅将新增证据提交给本独立Draft；不改PR#38的主异文表，未经对方明确整合不自动升级原书翻译或理论审查。
- 无Actions/CI/自动合并。
