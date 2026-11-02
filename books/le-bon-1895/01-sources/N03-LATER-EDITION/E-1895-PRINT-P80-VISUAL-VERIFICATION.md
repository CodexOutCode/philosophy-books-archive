# E｜1895 年 Félix Alcan 初版第80页：原印图像首次目视核验（解除 N03 关键字形阻塞）

> 2026-11-01 新的一手材料发现。这是一份实际拍照扫描页视觉核验，**不是 OCR、Wikisource 已校对文字、1905重排本或1906版替代**。本文件对本DRAFT PR内此前[E-1895-BOUNDED-RECHECK.md](E-1895-BOUNDED-RECHECK.md)的“初版未见”、[E-TRANSCRIPTION-DEPENDENCE-REVIEW.md](E-TRANSCRIPTION-DEPENDENCE-REVIEW.md)的“分母尚未验收”及[E-DENOMINATOR-SCENARIO-LEDGER.md](E-DENOMINATOR-SCENARIO-LEDGER.md)的“假设”构成**有图有扉页的后出更高等级证据**；原历史过程留档，不涂改旧阴性记录。本文件不代表Guillot和官方表XIX的引证链也闭合。

## 一、扫描资料同体扉页与正文双核

1. **整册可访问原书扫描PDF**：[BnF / Gallica 1895 扫描的公共在线 PDF 再发布副本](https://electrodes-h-sinclair-502.com/wp-content/uploads/2008/12/psychologie_des_foules__gustave_lebon_le_bon_gallica_ed_1895.pdf)。PDF开篇明示来源「Source gallica.bnf.fr / Bibliothèque nationale de France」；卷内扉页明确 `PSYCHOLOGIE DES FOULES / PAR GUSTAVE LE BON / PARIS / ... / FÉLIX ALCAN, ÉDITEUR ... / 1895`。**2026-11-01 实际打开 PDF 零基第5页的原书扉页图像，读到上述出版字形**，[直达该PDF第6页（1-based）](https://electrodes-h-sinclair-502.com/wp-content/uploads/2008/12/psychologie_des_foules__gustave_lebon_le_bon_gallica_ed_1895.pdf#page=6)。
2. 同一份 PDF，**实际打开零基第95页（原印79）及第96页（原印80）**。原印80左上印`80`，正文第§5「L'instruction et l'éducation」继续讨论教育与犯罪，图像文字清晰；[直达该PDF第97页（1-based）](https://electrodes-h-sinclair-502.com/wp-content/uploads/2008/12/psychologie_des_foules__gustave_lebon_le_bon_gallica_ed_1895.pdf#page=97)。
3. 原印80目标行实际看见：`... la criminalité est passée de 227 pour 100.000 habitants, à 552, soit une augmentation de 133 p. 100.`；同段作者也写`3.000 criminels lettrés contre 1.000 illettrés`。**决定性的字形是「100.000」而不是「400.000」**。本结论来自直接目视扫描印字，不是借助它的文本提取层读数。
4. 书目链索引：[Wikimedia Commons 上该1895年Alcan扫描的记录](https://fr.wikisource.org/wiki/Fichier:Le_Bon_-_Psychologie_des_foules,_Alcan,_1895.djvu)亦明确来源为 [Gallica ARK bpt6k82742z](https://gallica.bnf.fr/ark:/12148/bpt6k82742z)；但**该次新核证来源是可直接阅读的Gallica扫描PDF副本**，不能因为网页多个域名就虚称多份彼此独立的纸本证人。

## 二、电子层冲突现已可确切分级

| 来源、版本 | 目标分母 | 证据等级 | 本轮处理 |
|---|---:|---|---|
| **1895 Félix Alcan 初版扫描印页80**（本件PDF零基96页） | **100.000** | **一手影像，扉页与目标页同文件目视** | **初版读数验收通过** |
| [Project Gutenberg #24007](https://www.gutenberg.org/cache/epub/24007/pg24007-images.html) 1895标题电子转录 | 100.000 | 文字转录；与本次原印一致 | 此次**证实了其这一处字形**，不等于验证全书每字 |
| [Wikisource `.djvu/94` 校对文字层](https://fr.wikisource.org/wiki/Page:Le_Bon_-_Psychologie_des_foules,_Alcan,_1895.djvu/94) | **400.000** | 文字校对层；与1895原印图像相矛盾 | **此目标位置存在明确转录/校对层错误候选**；可由平台贡献者另据图片修订，项目不擅改外站 |
| 1905标签的Hurlus 2021再排PDF | 400.000 | 现代电子再排；并非1905原书照片 | 不升级为版本分歧原印证据 |
| 1906年 Alcan 第11版旧N03历史实见印页80 | 100.000 | 另一版次原印影像（历史已核） | 与1895这一处读法一致，但不因此证明全部中间版无异文 |

**改变了什么**：E任务的核心“1895初版写100000还是400000”已经从「电子文字有分歧、无法判断」升级为「**所见1895原印图像明确为100000，Wikisource该处400000不符**」。只对“这份原印扫描所示的1895初版”作核验；本轮没有对比另一独立的1895纸本，亦没有逐页目视所有中间印次。

## 三、未因此解决的第二层统计错误

假定227与552共享相同每10万人单位，`(552−227)/227×100 = 143.171806...`，**并非书中印出的133%**；文中省略了第二个552后面的口径，顺接理解通常沿用同一单位。共分母选择10万或40万不会改变相对增幅。故1895初版分母已判，**143.17%与133%数学不一致仍成立**。

但这只是作者印刷值之间的不一致；究竟哪个年份的犯罪统计、哪些被告定义、原统计表、是否是Guillot本人的统计或转引，都**需要F来源链直接证据**才能归责。不能以现代算术直接判定历史「教育致罪」因果方向。

## 四、可复核清单与文件处理边界

- [x] 同一 PDF 原书扉页目视：Gustave Le Bon、Félix Alcan、1895；
- [x] 原书印页80页码及犯罪段的100.000 / 227 / 552 / 133目视；
- [x] 对照Wikisource400.000及Gutenberg100.000，标注原印影像与再排/文本层区别；
- [x] 两端同单位算术核算；
- [ ] 另一份**独立1895原纸本**对校：非当前有限任务强制门槛；
- [x] Guillot历史误页码已由 F 的后续原印页独立核正为 **p312（六行数字和对 tableau XIX 的明确指称），p315 续文亦已图核**；这是另一项 [PR #44](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/44) 的成果，不能由 E 的 1895 初版校勘单独推出。
- [ ] Réville p520–527 正文、官方 tableau XIX 原表及勒庞统计的完整转引路线：仍属 F 的有界开放缺口，不因 p312 已核而宣称闭合。
- [ ] PDF源文件/原页二进制归仓：本轮通过Web在线可直接目视但**当前GitHub写入接口为UTF-8文本**，未取得可验证的本地PDF字节或校验和，因此只存原页直链、页码、视觉读数，**不谎称上传扫描件或有SHA256**。

本次只使用公开可访问且直接能打开的PDF扫描副本，无尝试破解受控Gallica访问或绕过授权；打开PDF实际图页(0-based)5/95/96，引用来源页与读数可供另一Agent独立复验。记录人仍为作者自检，不能宣称外部独审或整书出版级校勘。**GitHub Actions/CI 不创建、启用、触发、运行**。
