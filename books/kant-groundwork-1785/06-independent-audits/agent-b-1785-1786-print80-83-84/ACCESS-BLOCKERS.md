# Agent B｜访问与失败复现记录（2026-11-02）

## 本次真实获得
- [BSB bsb10926990馆方书目](https://www.digitale-sammlungen.de/en/details/bsb10926990)：**已读取**1785年份、馆藏号、数字对象号、152幅扫描、许可。
- [Paderborn 8074371馆方书目](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)：**已读取**1786 `Zweyte Auflage`、发行信息、CC BY 4.0。
- [Paderborn IIIF manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)：**已获取可读JSON文字**，看见第二部分Range和候选Canvas列表；JSON不含本次可辨认的实际像素。
- [Paderborn全册PDF入口](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf)：网页检索层返回约2533行派生可检索文本；其中原印页标签80、83、84与相关字样可搜索。**只获得派生文本，绝非对目标页图像的人工阅览。**
- [Orr异文注释#113–119](https://groundlaying.appspot.com/html/diffNotes.html)、[AA 436数字文字](https://korpora.org/kant/aa04/436.html)、[AA 438数字文字](https://korpora.org/kant/aa04/438.html)：逐行核对。
- PR #38研究分支上四份现有登记/审计文件：通过GitHub读取文字，未修改。

## 本次真实失败（不声称成功）
- BSB官方 [IIIF manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest) 页面读取失败；未得到目标Canvas的实际服务URI；测试BSB图像接口猜测序号也不可访问，**不保留猜测ID为合法图像见证**。
- Paderborn [第二节PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf) 被网页访问层拒绝，原因：18941157 bytes大于限制；Paderborn [全册PDF](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf) 可得检索文字但调用PDF页面截图（目标预估PDF零起99、102、103）返回400 / `Content length is too large: 40025253`。**未截取/看到任何目标页图。**
- Paderborn [canvas/8079002](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)和单页PDF `/download/pdf/8079002.pdf`以及pageview入口，在本网络读取失败；`canvas/8079005`、`8079006`仅从manifest范围推算，**未伪称测试图像成功**。
- 容器侧用 `requests` 访问BSB/Paderborn域名得到DNS NameResolutionError；独立下载工具获取分节PDF失败。
- 其他馆藏中1785 NYPL/IA、根特Google Books此前在PR #38已有**书目层**记录，本次未独立获得它们的目标页可读图像；不重复列为已核。

## 下轮合法升级标准
每个条目需要同时具备：①题名页或可信馆藏链的版本身份；②实际读取像素能辨别印页号；③逐字目视读法及上下文、原印行断；④可重现的图像URI或图片来源；⑤双版结果分列且AA1903独立标记。单独的OCR/转录、目录JSON或未经阅览的页图URL全部不足以获得D3。
