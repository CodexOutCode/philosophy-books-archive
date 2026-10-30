# 罗素《西方哲学史》项目断点交接（更新于 2026-10-31）

**唯一仓库**：`Urizums/edit-Philosophy-book-adaptation`；**工作目录**：`books/russell-history-of-western-philosophy/`；**现有工作分支**：`research/russell-r00-r03-migration`；[Draft PR #41](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/41)（未合并、未独立学术验收）。旧独立本地工程历史只做资料溯源，不重放其Git父链。

## 已有真实材料

- **R00**：底本政策、研究Flow、来源卡、验收制度、证据审计。
- **R01**：史学前言A7；跨章B8；笛卡尔/洛克/马克思C9；法德原语D4；洛克成文/出版E7；第一篇I§124 F4；Tyrrell/Locke文本接触与Waldmann研究G8；1681书目与1690初版据本H8；**新批次I6：财产权§§27–50、货币同意、1690据本对照1764 Hollis§50**；合计61个**候选**研究卡。
- **R02**：柏拉图七卡，待希腊原文语境/原版与独审。
- **R03**：康德十卡及A/B/AA比较，待原印、逐页与独审。
- **R04**：尼采八卡，遗稿谱系/原印与独审未完成。
- **R05**：逻辑史22卡，Frege/Peano/中世纪原印等仍待。
- **R06**：伊斯兰—犹太哲学研究，Ibn Sina阿语选页与译本争论尚待扩读。
- **R07**：Berlin/Broad书评等文本层部分实读，影页对齐与别家全文尚未完成。

所有未独审卡保留`provisional`；不能把研究卡数量误认整本完成。S156/S157为同一数字转录家族；S160是不同出版层的1764在线文本。**R01-I只观察§50异文，不能断定作者修订时间。**

## 下一次无需重复规划的切入点

1. 直读[本轮R01-I](../02-annotations/R01-money-property.md)、[异文对照](../03-comparisons/R01I-1690-1764-PROPERTY-CROSSWALK.md)和[负向访问日志](../05-audit/R01I-ACCESS-LOG.md)。
2. R01-J按“1690原印影页§50 → Hollis1764对应影页 → Locke生前中间版（如1694） → 修订归属/文本后出问题”的顺序落实；**只有拿到页图才升级来源级别**。另线保留Tyrrell1681 K4v/L1r及Google116页号未决。
3. 从哲学史评价回连Russell关于Locke的社会史判断；初印1945原页尚未取得，按已有S124后出网络文本的等级处理，不能伪称已核。
4. 按[唯一状态表](TODO.md)继续R02–R07独立问题审读，不擅改同库其他书的文件。

## 发布纪律

- 只修改`books/russell-history-of-western-philosophy/**`；不碰根README、其他书籍、PR #37共享索引。
- **用户已禁用GitHub Actions/CI额度：不得创建、启用、触发或运行GitHub Actions/CI，不添加`.github/workflows/**`。** 静态验证不等于CI。
- 同分支操作必须先读取最新远端HEAD/树，必要时fast-forward更新；不强制覆盖、不复刻PR、不自动Ready或合并。
- 仅内容独审、正式印次对校及远端合并后复核满足门槛，才可能改变发布状态。
