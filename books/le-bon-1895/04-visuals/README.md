# 可视化入口与历史快照

## 当前入口（N32）
当前完整可编辑关系以argument-network-complete.json（69节点/119边）及claim-workbench.canvas为准，30观点节点与当前annotations.json一致；旧LB14/LB29修订由N19前后记录追溯。N32-method-range-reading.pdf为本轮26页读本，N32-argument-controls.svg与N32-closing-coverage.svg为本轮图；N19-parliament-limits-reading.pdf作为N19历史阶段原注25与LB29修订页入口保留。

下方阶段计数是历史交付，不是当前总数；旧annotated-reader-30.pdf、map-1/2/3.svg和evidence-map.svg保留对应阶段的静态快照，不宣称已经包含所有后续细句/观点修订。当前主文字见../02-annotations/annotations.json和../READING-ROUTE.md，各Nxx图须与同名JSON配读。Canvas仍仅结构核验，未声称第三方应用导入实测。

## 首批可视化

- annotated-reader-first10.pdf：真实生成的11页阅读批注，首页+10条。不是对用户未提供中文PDF的页内编辑，而是章段可追溯批注读本。
- argument-network.svg：首10条阅读关联图；箭头仅供论证导航，不是实测因果。
- argument-network.json：可编辑节点及类型化关系；节点标签对应批注ID。

图中线条为示意导航，完整关系含义见JSON；现代证据尚未接入首图，不能把此图视为全书完工。原典、数据与文字是主参考，图与模板只辅助。

## 全30条版
- annotated-reader-30.pdf：32页（首页、30条、来源页），不是整本逐句批注。
- argument-network-complete.json：36节点（30批注+6现代源），80关系；普通阅读关联无因果方向，证据边区分窄支持/边界/替代机制等。
- map-1.svg、map-2.svg、map-3.svg：每图10条的阅读关联；跨组关系完整保留在JSON，不因分图遗漏而删除。
- evidence-map.svg：现代证据适配关系，不把所有边都叫证伪。
- claim-workbench.canvas：按JSON Canvas 1.0字段导出可编辑节点/边；本轮已做结构检查，尚未在Obsidian等第三方应用导入测试，不声称应用兼容性实测通过。
- DOT文件可用Graphviz编辑重绘；软件候选与官方许可见TOOL-CANDIDATES.md。

## 句级精读样例
sentence-close-reading.pdf 为3组11完整句的12页读本，每句原文与六维批注分开；正文源数据在02-annotations/sentence-samples/，SHA/字符区间可复核。它不替代原定30观点，也不声明全书逐句覆盖。


## N01更新
完整读本仍32页，封面、LB-12页和来源页更新；完整图现38节点82边，增加M07/M08到LB-12的限定性证据边。JSON/Canvas同步，证据图与第二分图重渲。旧版32页读本SHA及36/80历史审计见PR #2/#3；不覆盖历史验收说明。句级样例仍3组11句/12页，此轮原句细读不冒增全书句覆盖率。


## N02更新
完整图40节点86关系，新增M09/M10与LB-08/LB-29四条带限度说明的编辑关联；不是因果估计或对议会的实验验证。32页读本变化在封面、LB-08、LB-29和来源页，其余28页按同尺寸渲染PNG与N01字节一致。初始十条读本与句级样例保留为历史版本，不同步冒充当前全文。


## N04新增连续句群
原11句JSON/Markdown/12页句册原样保留；N04新增2组22句独立成册，合计5组33句而非全书覆盖。完整图现42节点88边，含两句群节点；N04另有可编辑JSON/DOT与6节点5边解释图，显示实用保留、制衡、强前提和张力，不作因果估计。32页全读本只变封面及LB-27/28（1/28/29页），另外29页同尺寸PNG与N02字节一致。新句册必须全页视觉检查，不沿用旧册验收。

## N20 / 技术法律与制度比较
[N20图](N20-argument-controls.svg)、[JSON](N20-argument-controls.json)、[Canvas](N20-argument-controls.canvas)、[14页读本](N20-technical-institutions-reading.pdf)。模块10节点11边，主图57/104；结构检查不等应用导入实测。旧PDF和静态图保持历史快照，新节点连旧LB29，不新增观点。

## N21 / 定义排除与领袖反馈
[图](N21-argument-controls.svg)、[JSON](N21-argument-controls.json)、[Canvas](N21-argument-controls.canvas)、[9页读本](N21-leader-feedback-reading.pdf)。8节点9边模块，主图58/105，节点箭头是可修订编辑关系，不是实证因果或已证矛盾。第三方应用导入未实测。

## N22 / 教育与地位评价
[图](N22-argument-controls.svg)、[JSON](N22-argument-controls.json)、[Canvas](N22-argument-controls.canvas)、[14页读本](N22-education-mobility-reading.pdf)。10节点11边模块、主图59/106，论证关系非新实验证明；Canvas应用导入未实测。

## N23 / 制度起源与效力
[图](N23-argument-controls.svg)、[JSON](N23-argument-controls.json)、[Canvas](N23-argument-controls.canvas)、[14页读本](N23-institution-origins-reading.pdf)。10节点11边模块，主图60/107；箭头为可修订论证关系，非新实验证明；应用内导入未实测。

## N24 / 革命与保守
[图](N24-argument-controls.svg)、[JSON](N24-argument-controls.json)、[Canvas](N24-argument-controls.canvas)、[15页读本](N24-revolution-conservatism-reading.pdf)。10节点11边模块、主图61/108，箭头是可修订论证关系，不是新历史/实验因果证据；应用内导入未实测。

## N25 / 整体与类比
[图](N25-argument-controls.svg)、[JSON](N25-argument-controls.json)、[Canvas](N25-argument-controls.canvas)、[9页读本](N25-collective-analogy-reading.pdf)。10节点11边模块，主图62/109；箭头是可修订论证关系，不是新实验证据；应用内导入未实测。

## N26 / 原因链与收敛覆盖
[论证图](N26-argument-controls.svg)、[JSON](N26-argument-controls.json)、[Canvas](N26-argument-controls.canvas)、[16页读本](N26-unconscious-heredity-reading.pdf)。模块10/11，主图63/110。另有[覆盖图](enhancement-coverage.svg)及[可编辑数据](../03-comparisons/ENHANCEMENT-COVERAGE.json)：固定N25已验收快照，颜色是直接主句册有无，不是质量分或现代证实率；N26是独立待验增量。应用内导入仍未实测。

## N27 / 两层原因与跨书证成
[图](N27-argument-controls.svg)、[JSON](N27-argument-controls.json)、[Canvas](N27-argument-controls.canvas)、[21页读本](N27-remote-immediate-reading.pdf)。模块10/11，主图64/111；边ID完整关系与来源查JSON，应用内导入仍未实测。旧覆盖图固定N25快照，不等当前完成率。

## N28 / 组织条件与动机推论
[图](N28-argument-controls.svg)、[JSON](N28-argument-controls.json)、[Canvas](N28-argument-controls.canvas)、[28页读本](N28-leadership-dependence-reading.pdf)。模块10/11，主图65/112；完整关系与边锚查JSON，第三方应用导入仍未实测。旧覆盖图固定N25，不混当前完成率。

## N29 / 效果、证据与责任
[图](N29-argument-controls.svg)、[JSON](N29-argument-controls.json)、[Canvas](N29-argument-controls.canvas)、[23页读本](N29-election-promises-reading.pdf)。模块10/11，主图66/113；完整关系和触发条件查JSON，应用内导入仍未实测，旧覆盖快照不改。

## N30 / 财政互惠与行政自由
[图](N30-argument-controls.svg)、[JSON](N30-argument-controls.json)、[Canvas](N30-argument-controls.canvas)、[32页读本](N30-fiscal-administration-reading.pdf)。模块10/11，主图67/114；完整关系及证据触发看JSON，第三方应用导入未验收，旧覆盖快照不改。

## N31 / 周期与命名
[图](N31-argument-controls.svg)、[JSON](N31-argument-controls.json)、[Canvas](N31-argument-controls.canvas)、[39页读本](N31-civilisation-cycle-reading.pdf)。模块10/11，主图68/116；新增连LB30及LB04，旧LB04锚/结论同步实质修订，不能称纯追加。应用内导入仍未验收。

## N32 / 收尾
[26页读本](N32-method-range-reading.pdf)、[论证图](N32-argument-controls.svg)、[JSON](N32-argument-controls.json)、[Canvas](N32-argument-controls.canvas)、[当前30覆盖图](N32-closing-coverage.svg)。模块9/8，主图69/119；覆盖图只标证据入口，不给判真分数。旧N25图为历史，第三方应用导入仍未验收。
