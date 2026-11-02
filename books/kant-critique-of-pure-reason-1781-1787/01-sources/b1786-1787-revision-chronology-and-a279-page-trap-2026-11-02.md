# 1786—1787 《纯粹理性批判》二版的修订时序与 A279/B279 同号误版陷阱

**日期**：2026-11-02；**任务**：Issue #53 的 1787 B 版目标印页来源鉴别；**交付等级**：历史出版时序（二手编目/翻译引述）+ 1781 A279 数字校对页面的版次原锚；**不是** B275–279 的1787原纸印目视，也不是作者修订动机的档案定论。

## I. 新的有界时序证据（来源的层级必须随引文一起保留）

| 日期 | 具体可核事实/线索 | 本轮直接看到什么 | 证据能力与界限 |
| --- | --- | --- | --- |
| **1786-04-07** | 康德致 **Johann Bering** 信谈及计划中的改订本，意在大幅修订，却强调不更改其系统「本质部分」；现代英文转引见 Steve Naragon, *Kant’s Writings*，给信件号 #266、AA X **441**，译本 Zweig 1999, p.249 | 阅读曼彻斯特大学作者整理的 [年表1787段](https://users.manchester.edu/facstaff/ssnaragon/kant/Helps/WritingsData.htm)；**没有**亲查1786德文书信原印/手稿或Zweig1999全篇 | `LETTER_SECONDARY_QUOTATION`：可靠研究检索锚；不得将「本质不改」升格为逐段A/B不改的事实 |
| **1786-11-21** | *Allgemeine Literatur-Zeitung* 出版消息曾把拟中的纯粹实践理性批判纳入新版本计划，后者后来独立于1788年成书 | 同一曼彻斯特年表给 vol.4, col.359；**未目视当时该期报刊印页** | `PUBLICATION_NOTICE_SECONDARY_REPORT`：这是计划/宣传状态，不是二版终稿或实践批判真的收入1787书中的物证 |
| **1787-01-30** | Hamann 致 F. H. Jacobi 书信据转述说，康德在1月初将手稿送交出版方 | 同一年表注明 *Hamann Briefwechsel* 7:104–105；**未目视书信原物/书信学批判版印页** | `CORRESPONDENCE_SECONDARY_REPORT`：最多支持已有手稿送印，**不能**推出整个B序言脚注、B275修正建议及所有校样在此日最终固定 |
| **1787 出版** | Hartknoch 1787第二版，XLIV+884，BBAW FU Berlin馆藏 `G 18 <2>` | BBAW的[官方二版馆录](https://kant.bbaw.de/de/abt-i/die-drei-kritiken)直接列身份、格式、签名 | `PRIMARY_INSTITUTIONAL_BIBLIOGRAPHY`：版次鉴别正确，但目标 B279 图仍未显示 |
| **1904 / 1911** | AA 卷 III 1904第一印/1911再印 | BBAW[学院版卷表](https://kant.bbaw.de/de/akademieausgabe/werke) | **不属于1787年作者原印**，不能据这两个年份推断原版B279字形 |

**核心认识论裁决**：康德的「本质不改」是1786年**作者意图自述**，而A/B编排、先验演绎重写、观念论驳斥的加入属于必须由两版直接文本证明的**出版成品差异**。两者可以共存。特别是所谓B275修订建议必须分成：已印1787正文、同版序言脚注所提议的文字、学院版编辑处理三个不同对象；上面的时序资料**无法**判断特定校样在何时经过何次作者修改。

## II. 新确证的同页码误版危险：A279 不是 B279

- 德语Wikisource [Seite:Kant Critik der reinen Vernunft 279.png](https://de.wikisource.org/wiki/Seite:Kant_Critik_der_reinen_Vernunft_279.png) 页眉及文末引用**明确写1781**，其印页号279，章题是 `Von der Amphibolie der Reflexionsbegriffe`（反思概念的两栖性/混淆），**并不是1787 B279 的《观念论驳斥》末部附注**。
- 这个网站的 `279.png` 及图片URL看上去最容易让搜图者认为「Kant p279」，而且这个A页确实是同一作品原始古字体影像。**只以图片URL或印页号匹配，却不核该页原物出版版次，将产生高置信度的错误引证。**
- B279在后期文本的论证域对应AA III p193的注3与第三公设过渡：例如[Bonner AA III 193行13–33](https://www.korpora.org/kant/aa03/193.html)，行22在线显示 `mu`，行32的 `muß` 完整显示。此为**学院版数字转录锚**，不等于已经目视1787 B279印页，也不证明1904的原印纸面有无漏字。
- 因此，针对Issue #53 的每张候选图片必须记录身份键 **`(work, edition-year, edition-number, holding-copy, printed-page, image-URL)`**。只给 `printed-page=279` 或 `author=Kant` 一律不足以验收。

### 双版页号的具体鉴别样例

| 候选证据 | 出版身份 | 所示内容 | 能否支持1787 B279历史字形 |
| --- | --- | --- | --- |
| Wikisource `Kant_Critik_der_reinen_Vernunft_279.png` | **1781 A279** | `Amphibolie` / 莱布尼茨式反思概念讨论 | **NO**（错版，尽管它是真原印页） |
| Bonner `aa03/193.html` | **1904/1911学院版数字转录**，卷III的1787文本 | B版本注3以及网上单字 `mu` 疑点 | **NO**（未见原印，数字文字不能替代） |
| 曼彻斯特对二版1787的年表 | **现代二手书信与出版历史资料** | 1786修订计划、1787送稿时间 | **NO**（可限定诠释，不可证明具体字形） |
| BBAW 1787 FU Berlin `G18<2>` | **1787二版原书馆录** | 同书真实馆藏签名与页数 | **NO**（本轮没有读到目标原印页图） |

## III. 本轮访问实测与结束条件

1. 本轮打开Commons **AA III1904整卷**的原书[首页实图](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf)，确定首页印有1904和Band III；点击整卷原始PDF时网页读取器回报11,554,406字节超过容量；尝试直接访问后部目标单页缩图失败。**实际没有看到印页193。**
2. 本轮再查Google Books `1FfQpI2rW1kC` 直达 `pg=PA279` 仍无法在文本网页渠道取回图像；IA Ghent `bub_gb_qZEPAAAAQAAJ` 的XML／metadata分页端点亦无法在本轮网页通道访问。以上是**接口受阻**，不能写成不存在历史页。
3. BBAW Digicat目标页仍无图形浏览器实读，RSL模糊目录未新解，1790 e-rara虽有IIIF仍是不同版次。图像门状态维持 **`B1787_B279_TARGET_VISUAL_BLOCKED`**、**`AA1904_193_PRINT_VISUAL_BLOCKED`**。
4. 若无任何目标真图或书信原印，仅可新增**有界检索/误配纠偏**，不再重复电子异文“多数投票”、不延伸D66式无源哲学讨论。
5. 与已有[D65主代理验收/停止门]一致：此乃**独立来源审计**，不覆写已冻结哲学研究，也不宣称新的独立盲审或任何批量哲学门 PASS。

**操作边界**：只在 PR #55 自己分支的 `01-sources/` 添加独立文件；主 PR #40 不更动，Issue #53 保持 OPEN，Issue #54 盲审不侵入。不创建、启用、触发或运行 GitHub Actions/CI；本轮没有合并。
