# R01-H 1681/1690初版证据定位层级

|卡号|对象与定位|读到什么|没有读到什么|
|---|---|---|---|
|R01H-C01|S153 Folger catalog ESTC R12162, extent [8],136,97-160,209-260,[4]p; S154 Grub Street same ESTC family|馆藏原书条目可直接核Tyrrell初版存在页码回退和后续跃进；因此阅读K/L帖时不能直接把印页97误判印刷顺序是第97页。|Folger和Grub Street均复用ESTC数据，两个网站不是两次亲自校勘；没有亲看K4v与L1r扫描影像。|
|R01H-C02|S146 Google 116-page catalog vs S153 extent [8],136,97-160,209-260,[4] + plate; S155 original pagination editorial note|正文编号三段实际对应136+64+52=252个有编号位置；加前置无编号8、后置无编号4约为264个纸面页，另有肖像插页；末页号260是最大的数字，不等于实际连续260个正文页。|无法断言Google为何显示116页，是其数位对象不全、OCR页统计还是另有副本差异；该原因未有直接馆藏解释。印页数的算术重建亦不等于已亲数纸叶。|
|R01H-C03|S149 Waldmann accepted PDF appendix; S153 Folger catalogue; S155 original-pagination edited text|Waldmann提出K仅四叶、后接L而印页由136跳至97的印刷形式；Folger和另一个底本编辑本的说明支持这条换序客观存在。可能由换印工、排版计划错误或手稿重新配置解释。|此次无法直接打开Tyrrell原印PDF供图像校验，印工字体宽度/水印的测量仍完全依赖Waldmann而非项目独立复算。|
|R01H-C04|S156 EEBO TCP A48901 Book II Ch V §26, printed ~p245; S157 display §26|早版转录明确表示自然果实和野兽最初共同属于人类、但为吃到果实或鹿肉必须先让具体个人取得使用权；借北美原住民例形成可争的排他占有论证。|1690作者意图和首印字词仍须对页图；‘鹿肉’例子也可能受共同的欧洲海外叙述，不证明两人有单向借鉴。|
|R01H-C05|S156 TEI Book II Ch V §27 / printed page245-246, Res Publica S157 §27|Locke以个人对自身、体力和劳动的所有权解释共有物转为私物；论证同时附加剩余资源‘足够且同样好’的限制。|劳动混合是否足以创造所有权本身有逻辑挑战；‘足够同样好’在货币积累后如何生效需要跨§§28–50核验。|
|R01H-C06|S155 indexed edited Tyrrell p112–114, S159 1681 scan OCR p112 excerpt; S149 Waldmann 2025 comparisons|索引中泰瑞尔谈移民/原住民土地：已被劳动经营的土地不得未经同意夺取，且认为初占也能创设某种产权，既与Locke劳动产权相近又不完全等同。|目前只是搜索索引可见文本与后人编辑版本，1681完整L帖扫描尚未直接可读；不能把p112这个印页强行定位到L帖，页码重复、需注明首/次序列。|
|R01H-C07|S156 EEBO-TCP A48901 XML, S157 Res Publica derived display, S158 UIUC separate catalog of physical copy|1690版文本依据EEBO TCP keyed TEI，可在Res Publica逐节阅读，Source Library另指向UIUC实体扫描集；前二者同一数字化转录底本，第三者尚未亲核目标扫描页。|Res Publica声称用不同扫描OCR交叉核词，那是网站编辑操作的声明而非我们亲自检验，不能把它与我们自己的目视校勘混同。|
|R01H-C08|S156 EEBO TCP 1690 Chapter III §§19–20 then Chapter IV §22; S157 edition about describes no §21 in first print|Res Publica的底本说明标明1690首版没有§21、后版补入该号；该旧印数字缺项应在项目引文规则保留，防止后续代理直接假设各版节号连续。|此为文本编纂/标号差别，不等于现代版本另添实质哲学论点；改判须核具体后印本增加什么措辞。|

## 数字见证家族与负向断言
- S153 Folger 与 S154 Grub Street：两网站均属 **ESTC R12162书目描述家族**，只说明同一版式元数据可核，不应加总为两份独立物理原书检查。
- S155 Hart 2023 数码编辑原著（本轮**网页检索摘录可读，直接打开502**），S159 1681扫描**搜索索引可读，PDF直接超时**；可做原著阅读入口，但不满足本项目“已视觉核K4v/L1r和水印”的验收。
- S156 EEBO-TCP A48901 1690初版 TEI 逐节真正阅读；S157 Res Publica 在这一版基础上提供可点的句段，属于同一文本家族。S158 是 UIUC 1690首版扫描的**入口和藏本信息**，还不是目标页已直接肉眼校核。
- 与本项目早期 S145/S148/S151 **1824编辑本**相比，S156有更优的时代印本出处，但TEI XML仍非我们亲自阅读一印的页面照片。
- 最后页号260、Google Books页数116、目录推算的252正文实体页及264加前后未标页位置，**属于不同计数语义**，不能互相替换。

参见 [计数JSON](R01H-PAGINATION-LEDGER.json)、[正反两方面论证](../02-annotations/R01-first-print.md)。
