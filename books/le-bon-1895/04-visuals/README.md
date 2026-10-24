# 首批可视化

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
