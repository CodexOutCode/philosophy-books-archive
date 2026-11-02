# 《乌合之众》D / E / F 三项有界独立内容验收与整合记录

核查日：2026-11-02。验收对象：[E #43](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/43)、[F #44](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/44)、[D #42](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/42)；按 **E → F → D** 顺序。此文为**与原交付者分开的二次内容复核**，不是学术期刊同行评议、统计原始数据复现或正式出版审核。本文件在 D 的研究分支上留存，**在合并前不属于 main 成果**。

## 结论摘要与严格适用范围

| PR | 有界内容验收 | 不应宣称 | 当前仓库状态 |
|---|---|---|---|
| **E #43** | **通过**：1895 Félix Alcan 版同一扫描 PDF 扉页及原书印页80真实图像核验，印字 **100.000**；227→552 同单位增幅独立复算 **143.171806%**，原书实印 **133%** | 解释133误差原因；全书逐页校勘；F的数据转引已闭合 | 继续 Draft；不 Ready/不合并 |
| **F #44** | **有界通过**：Guillot原印 **312** 页明确引用 tableau XIX、列出六组accusés数字；原印315页续文已核；证明**作者确实提到表**，不等于表本体已读 | Réville 520–527全文、司法部原表XIX、Le Bon→Guillot确切统计转引链已完全确认 | 继续 Draft；不 Ready/不合并 |
| **D #42** | **有界通过**：五项观点适配、至少四篇现代论文的关键表与方法定点复核；保留正反结果、随机分派层级、统计单位和外推限制 | 所有30条现代系统综述、直接证伪勒庞心理群体理论、原始数据库复算/外部同行审核 | 继续 Draft；不 Ready/不合并 |

**不能混同三个“通过”**：内容限域合理并有证据，不等于所有历史引证闭环、整篇论文完成独立复算或 GitHub“可合并”就是学术验收。旧 N01–N32 冻结验收不重新研究。

## E｜原始扫描逐页独立检查

- 实际打开 [Gallica/BnF来源扫描PDF副本](https://electrodes-h-sinclair-502.com/wp-content/uploads/2008/12/psychologie_des_foules__gustave_lebon_le_bon_gallica_ed_1895.pdf)：PDF零基 **5** 页=1895 Félix Alcan版扉页，零基 **96** 页=原书印页 **80**。印页80清楚见 `227 pour 100.000 habitants, à 552, soit une augmentation de 133 p. 100`，还实见同段 `3.000 ... contre 1.000`。
- `(552-227)/227*100 = 143.171806...`，比实印133相差约10.17个百分点；**不能据此定责任源头**。Wikisource此处400.000文字层与已见1895原印不符，Gutenberg该处100.000与之相符；电子文字层不是一份独立1895纸本。
- **经修订**：[E 原页报告](https://github.com/Urizums/edit-Philosophy-book-adaptation/blob/996b81e8aa02919657d8116d958c662407ae85c2/books/le-bon-1895/01-sources/N03-LATER-EDITION/E-1895-PRINT-P80-VISUAL-VERIFICATION.md)的末尾旧“Guillot p314”待办，已改为 F 的 **p312/p315 已见**与 Réville/原表仍未见的分离记录。修订提交 `996b81e8`。
- **判定**：E 的窄问题初印分母字形已解决；仍保留增长率的来源解释开放，不为未知额外开无界检索。

## F｜原书第312、315页与“引用→原表”断链

- 实际目视 [Guillot原书Gallica选章影印](https://enfantsenjustice.fr/IMG/pdf/les_enfants_et_la_prison_a_paris_a_guillot_1889_-2.pdf)：PDF零基 **5** 页=原印 **312**，零基 **8** 页=原印 **315**。312下半页写 `dernière statistique (tableau XIX)`、按追诉行为分类的 `accusés`，并列：73/218、5/14、67/113、214/610、15/56、411/1216。独立合计为 **785/2227**，比例 **2.83694**。
- 印312末行 `brutalité accom-` 经插画与空白页续至印315 `pagne souvent l'ignorance`；可以确认这是Guillot**对所指报告的转述**，并可区分Guillot自己的评价。**未见该 tableau XIX 官方表图**、未核该报告具体年份卷页；不得写“官方表确认六项数字”。Réville原文只完成书目及扫描载体定位；不因Dupuy转述而冒称Réville本人已读。
- 新版 [SOURCE-NETWORK-F-20261102.json](https://github.com/Urizums/edit-Philosophy-book-adaptation/blob/research/lebon-F-guillot-chain-20261101/books/le-bon-1895/01-sources/N05-GUILLOT/SOURCE-NETWORK-F-20261102.json)仅把G01→TABLE升级为**Guillot原印明示指称**；`TABLE`的具体身份未证，LB→G01作为具体书目引用仍是候选，不因比值接近3而硬连。
- 同期文献 [1887 Maurice Yvernès](https://www.numdam.org/item/JSFS_1887__28__360_0.pdf)（数码文字层定点可读；此次截图尝试超时）和 [1895 Émile Yvernès](https://www.numdam.org/article/JSFS_1895__36__314_0.pdf)（原刊**316页此次成功目视**）支持当时已有教育人口分母不足的统计方法讨论，但不构成勒庞实际使用它们的转引证据。
- **经修订**：F 最终收束稿原本指向 E 临时分支的超链接，改为E已提交 `996b81e8` 的**不可变提交地址**；合并前后均可定位，不依赖是否删除研究分支。修订提交 `2a50a6c5`、再更正链接 `c714bfd1`。
- **判定**：根据原 TODO 的合法原页/明确断链/有界停止标准**可验收**，但来源谱系**不闭合**；Réville正文、司法部表XIX、227/552/133原数据出处保留为有证据条件的新工作入口，而非当前阻断项。

## D｜原论文方法及表格的实际独立抽核

1. **Laughlin等（2006）**：直接目视 [APA官方论文印页648 Table6](https://www.apa.org/pubs/journals/releases/psp-904644.pdf)。表中未标a的`t=2.72, 2.76, 2.88, 3.11`与脚注“除a外均 p<.001”在常用单侧t检验下不一致；交互`F(1,117)`与声明的4×2完整交互常见分子df=3存在**报告层疑问**，不得擅自替作者更正为F(3,117)。200独做者与2–5人组比较的是**对应任务名义最佳单人**，不代表每个实际组员经独立前测的最佳者，也不证明政治议会能力。
2. **Fazio等（2015）**：目视 [印页996 Figure1](https://bear.warrington.ufl.edu/brenner/mar7588/Papers/fazio-jepgen2015.pdf)；“demonstrated knowledge”与“estimated knowledge”是不同分组。已知错误信息1–6真确评分 `2.59 新→2.93 重复`，仅能说分数上升，**两均值都低于3.5**，不能等同“多数确信为真”。
3. **Bauer等（2024）**：目视 [City大学存档提前排版PDF内页11、13–14、16](https://openaccess.city.ac.uk/id/eprint/32405/1/jvad072.pdf)。E1第一阶段随机条件包括Individual / GC_Hidden / GC_Observed，**Group始终为其后共同决策阶段**，不可称为独立随机的第四臂；`795人`与Table1`1047 observations`/聚类数不是同一对象。JDG特定破坏选择 `13%→2%`，PDG背叛 `46%→55%` 方向相反、博弈激励不同，均须同报；也未直接测“主观责任感完全消失”。该PDF内部advance页码不冒正式22(5)期的印页。
4. **Park（2017）**：目视 [Essex接受稿内页15 Procedures和32 Table3](https://repository.essex.ac.uk/27766/7/Hearing%20LSQ_Final.pdf)。`135学生/15个session/每处理3场`；明说随机分派**角色**，每轮重新随机配组，但**未见处理条件随机分派到session的明确说明**。表3`Observed rate*`为session级，未加星为决策级；BIAS听证预期.50、实测.25，NEUTRAL预期1、实测.73，重要反向结果不能删；每处理360次决策不是360个独立session，有效证人选择样本BIAS n=91。真实议会立法质量及议员意见变化**均未测**。
5. **Brashier等（2020）**：直接目视 [Cognition论文PDF内页4–5](https://static1.squarespace.com/static/5c8baca1e5f7d136349ea789/t/5d7bbae74e663e641fc78526/1568389864169/Brashier%2C%2BEliseev%2C%2B%26%2BMarsh_2020.pdf)。实验4报告 `89参与者`且文字另提3失访+1排除，与`F(1,87)`和两组`t(45)/t(42)`所对应的分析89人之间存在**数字口径解释缺失**。不能直接断言确有93人招募或原结果作废；实验2非显著、实验3/4显著的差异仍须保留。

**D判定**：五条观点中至少LB08/09/12/22/29按已提交方案达到有限适配审查要求；主要实验数值、设计与外推警戒在新文档中已正确披露。未进行OSF/原始试验数据库重算；不能改写30条主观点或宣布勒庞论证整体已被证伪。

## 文件、链接和合并影响

- 三PR当前文件变动 **E4 / F8 / D7（含本文件前D为7）**，各自修改范围分离：`01-sources/N03-LATER-EDITION`、`01-sources/N05-GUILLOT`、`03-comparisons`。本审计新增加一个 `05-audit` 文件，D变更数应变为 **8**。
- 已读取相应分支文件并做**本地相对Markdown目标的静态路径解析**：E4、F7和D7原始研究Markdown内部相对链接全部命中各自分支/主线已有路径；F的跨PR引用用E的固定提交链接，作为整合前的稳定交叉定位。**这不是全体外部网站存活性保证**。
- **合并顺序固定 E→F→D**，完成后才能在main更新TODO勾选和统一导航。不要将E/F/D研究分支引用误写成已经在main。
- **合并门禁**：核验main和三个PR head的完整Git tree，未发现任何 `.github/workflows` 或 `.github` 工作流文件，树响应未截断；这说明项目内已检出的workflow文件为0。但是**仓库Webhook/外部CI设置和GitHub Actions配置接口未获可验证读取**，因此**无法保证写入main绝不触发所有既有外部CI联动**。根据用户明确停止条件，本轮**不执行Ready/merge，不启动/触发/运行Actions/CI**。即便GitHub`mergeable_state=clean`，也不视为学术验收或安全合并保证。
- 待具管理权限者确认不存在可触发的Webhook/外部CI后，按E→F→D各自做最终head/文件差异读回、正常Ready/merge、main文件与目录链接复核；如无法确认，继续保留已验收Draft并使用PR评论作为审计记录。

## 未解决项与下次只需追踪的入口

1. **E**：133%印刷数字的来源归因、年别/被告口径/原统计表，暂不回溯升级；初版原印100.000字形已核。
2. **F**：Réville原文520–527；`tableau XIX`所指官方原件、年份、具体6类数据；Le Bon 3,000/1,000及227/552/133确切转引链。**不得无证据投票连接**。
3. **D**：M09脚注/自由度正式勘误与原分析df、Bauer E1分析数据和随机层级、Park treatment→session分配证据、M06 89人报告口径、现代心理群体与议会外推。这些是明确、有界的精度问题，不要求无限搜集。

**本轮执行行为**：独立开放原页图核、PDF单页截图、算术复核、GitHub文件与链接静态检查；E/F小范围订正已提交；本审计为新增交付。**没有创建、启用、触发、运行 GitHub Actions/CI**，也不把zero checks称为CI通过。
