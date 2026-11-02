# F｜引证链阶段验收与最终证据分层：哪些已经完成，哪些不能宣告完成

> 2026-11-02；为 `00-control/TODO.md` 的 F（N05 Guillot 来源链）做一次**有界终审**。当前完成的是“原书关键页+来源关系核对+有界阴性断点”，**不是**“从勒庞到Guillot到司法部数据的所有原始边已闭合”。这一区分直接决定 PR #44 是否适合审稿与合并；作者自检不是独立审稿。

## A. 正式裁断：4项已证、3项未证

| 证据问题 | 当前最高级别 | 直接原件或具体可查出处 | 状态 |
|---|---|---|---|
| **1895 Le Bon 本文教育犯罪统计的原印分母** | **初版同一PDF扉页＋印页80原印图像已见**（E独立PR#43） | [1895 Alcan初版见证](https://github.com/Urizums/edit-Philosophy-book-adaptation/blob/research/lebon-E-first-edition-variants-20261101/books/le-bon-1895/01-sources/N03-LATER-EDITION/E-1895-PRINT-P80-VISUAL-VERIFICATION.md)：227/100,000→552仍印133%；同分母数学上为约143.17% | **已证排印、不等于已证统计来源** |
| **Guillot实际印页及六项数字** | **原印图像已见**；不是此前p314仅OCR | [Guillot原书印页312](F-GUILLOT-PRINT-P312-VISUAL-AUDIT-20261102.md)：73/218、5/14、67/113、214/610、15/56、411/1216；手动合计785/2227 | **已证，旧误页码312/314已纠正** |
| **Guillot对表XIX的指称** | **Guillot p312原印图字已见** | 原印 `dernière statistique (tableau XIX)` 和 `accusés`，仅证明书中明确提及一张表；[带页证新版关系图](SOURCE-NETWORK-F-20261102.json) | **“指称”已证，“官方表本体”未证** |
| **1890 Dupuy如何描述Guillot/Réville** | **1890评论原印两页历史已见** | [Ernest Dupuy《Revue pédagogique》16(1):456–457](https://education.persee.fr/doc/revpe_2021-4111_1890_num_16_1_7389_t1_0456_0000_1)。可直接说“Dupuy转述Réville”，不能写成Réville亲笔 | **已证二手同时代报道** |
| **Réville自己的8页全文** | 文章**期刊卷、日期、期号、印页和数字档案确证**，目标8页**仍未见** | [Criminocorpus书目](https://criminocorpus.org/en/bibliographie/ouvrages/88944/)：1890-04-26、第17期、`Revue bleue`总卷45/第三系列卷19、p520–527；[Commons原卷DJVU](https://commons.wikimedia.org/wiki/File:La_Revue_bleue,_tome_45,_1890.djvu)，832叶、29.54MB、源Gallica `bpt6k2148218` | **未完成正文核查** |
| **官方司法统计表XIX原表** | `tableau XIX`的名称/编号通过Guillot原印直接见，但**哪一年哪卷哪页未核** | 搜索到[1888年出版的官方《Compte général》哈佛藏本目录](https://books.google.com/books/about/Compte_g%C3%A9n%C3%A9ral_de_l_administration_de.html?id=jY8NAAAAYAAJ)，系**官方统计系列的候选入口而非已匹配的“表 XIX”** | **未完成原表定位** |
| **Le Bon 数字承袭自 Guillot/Réville** | Le Bon点名Guillot；Guillot 785/2227与Le Bon约3000/1000只是数值级近似 | 无直接原页证明“Le Bon在1895年抄自Guillot印页312”或“227/552/133来自同一官方表”；勿由2.837≈3建立直接引证边 | **未证：禁止升级为确证引用** |

## B. 本轮新的硬证据定位与未能打开的具体接口

1. **正式卷册馆藏的额外证据**：[ISSN 2419-4743记录](https://portal.issn.org/resource/ISSN/2419-4743)在公开检索摘要列出HathiTrust已保存 `ser.3:t.19 (1890)`、1890年上半年以及Gallica该刊历年数字化。**本轮点击该ISSN页面后返回Anubis Access Denied**，因此这只是**公开检索摘要提供的馆藏线索**，不是已进入HathiTrust卷页查到Réville全文。
2. **Gallica直接页接口失败**：针对 `bpt6k2148218` 实际尝试 `/f520.item`、`/f520.texteImage` 和IIIF `/manifest.json`，当前网页访问工具返回“not accessible”；不自动认为目标印页=数字图像叶520。
3. **Commons影像文件无法直接在本文环境提取**：已打开Commons文件描述及其公开原始文件链接（832叶，29.54MB）；点击原文件被网页工具报告unsupported DJVU content-type；容器外网DNS无法解析，尝试的文件下载服务对该地址未能接收。因此**没有在容器内拿到全卷字节、没有打开本地DjVu查看520–527、也没有可校验的hash文件**。
4. **Wikisource仅有同卷542/543页被校对**，直接打开其目标第520/527页面返回not accessible；不能用“同卷另页有文字”或未标定的扫描页偏移填补8页证据。
5. **受版权或访问限制的商业复印不替代馆藏实读**：找到[1889/1890原刊收藏与期号售书目录](https://www.abebooks.com/magazines-periodicals/REVUE-BLEUE-POLITIQUE-LITTERAIRE-27e-ANNEE/21868969110/bd)可核第17期印513–544及文章题名；但仅是书目/实物销售列表。ForgottenBooks出售1890总卷的转制版或限制试读，同样不当全文证据。
6. **官方报告线索**：Google Books的1888《Compte général de l’administration de la justice criminelle》候选卷为哈佛大学扫描的法务部系列，出版信息“Imprimerie Royale, 1888”，**目录不能说明统计年份、表号及数字匹配**。把它留下作为确切下一读本入口，不造“已找到官方Table XIX”。

## C. 这批资料能支持的历史分析，不可被单一比率替代

- 六组记录是**被告按被起诉事实和文化程度的类别计数**，不是两个教育层次中各自被告比例。就算1,000名不识字者对应2,837名识字被告，也不能在缺乏**同一时点、同地区和年龄结构相应人口分母**时，比较两种教育层次的刑事被告风险，更不能评价教育的因果影响。
- [Maurice Yvernès 1887和Émile Yvernès 1895原刊文字层核查](F-1887-1895-STATISTICIANS-PRIMARY-TEXT-RECHECK.md)证明十九世纪同期统计学界确已明言这种分母缺口。两篇不是Réville、不是官方表XIX、不是Guillot的直接出处。
- Dupuy在1890年发表的评论给出按人口分母计算的示范（约每百万不识字者152名 vs 识字者65名），但**评论者的人口比例、四舍五入、年度和被告抽样口径均不能自动代表官方原表方法**；也不能把它回填为Réville原文。


### 本轮追加的原印跨页反向证据（Guillot 312 → 315）

**2026-11-02再次实际打开原书影像**：[Guillot印页312（PDF第6页）](https://enfantsenjustice.fr/IMG/pdf/les_enfants_et_la_prison_a_paris_a_guillot_1889_-2.pdf#page=6)与[印页315（PDF第9页）](https://enfantsenjustice.fr/IMG/pdf/les_enfants_et_la_prison_a_paris_a_guillot_1889_-2.pdf#page=9)，跨插图和空白页续接。Guillot在列出6项数字之后，明确写**所引报告表达了“brutalité accompagne souvent l'ignorance”**（暴行常与无知相伴）的方向，随即自己借六行原始计数主张某种教育与恶性犯罪“不互斥”。这是**原始统计报告的转述意见**与**Guillot自身从绝对数作的推论**之间的明显张力；但因表XIX官方报告原件没看到，不能将他对报告的转述直接说成报告全文已独立核实。须将「报告原表事实」「Guillot对报告的转述」「Guillot的政治与教育论断」列为三种不同证据层次。

## D. 对PR#44的验收建议与停止条件

1. **F任务“合法取得的原页文字/数值、有界链路分级、不扩大伪引证、交付可审查文件”已达到可审稿程度**：Guillot p312是突破，旧p314误记已订正；新版来源网络仅上调G01→TABLE的“原文明示引用”，没有伪称官方表实见。
2. **不可以标记为完整来源谱系闭合**：Réville本文520–527、表XIX真正官方统计表、Le Bon 227/552/133的原数据和转引路线均未在可用原页得到证明。不能把未得PDF解释成文献不存在。
3. **后续必须有新增原印证据才重开**：审读者在常规图书馆PDF/DjVu工具中用Commons 1890卷或HathiTrust 3e série t.19 **先以印页520/527核原页号，再逐页对照8页**；随后检索官报《Compte général》1880年代各年度中**实际表号 XIX及六类数字**，核年份与被告/案件分类。每条升级须存原页、版本、表标题、数值、扫描编号，不靠OCR摘要。
4. **本轮建议维持Draft、请另Agent独立来源校验，再决定是否以“有界来源链核验”合并**。原N01–N32冻结文档不改、旧SOURCE-NETWORK.json不覆写、不得用“GitHub可合并”代替内容独审，也**未创建/启用/触发或运行任何 GitHub Actions/CI**。

**单独判定：本轮可以完成 F 的有界交付与闭环外剩余缺口登记；不能诚实地宣告 F 的所有历史来源节点已经实证闭环。**
