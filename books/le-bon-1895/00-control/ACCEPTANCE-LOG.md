# 阶段验收日志

## PR #1 / 第一批
- 初始化基线：e21426c5326c7fc73cb463a737bbe336b22408bf。
- 已审head：5b19856bb755b003359cdc846cc638feb3fc20ec；正常合并main：b2009d88170d37b50dc83dd6ba7004d13b495355。
- 20文件blob核验一致。原典10+首10条20=30/100。

## PR #2 / 全30观点与现代对照
- 已审head：27dd1110e05666bea1e59c23e3fc9929579320bb；正常合并main：9b4d83d7c43c8667041b4eb95ba4c5be47d7b284。
- 43文件blob核验一致，后20条40+VIS10+AUD10，累计90/100。32页PDF哈希57c076a2ec21823e01781261472b25b23d87a4beee53032fc40920ce9eadfc23；原有首批11页PDF保留。
- 两PR均先Draft、核内容/审查/检查后Ready，使用expected-head普通合并。最新评论和评审为空；0 check runs/0 statuses，combined显示pending是无status的默认信息，不写CI通过。保护读取403、rulesets403已经记录，未改设置或绕过。

## PR #3 / 句级样例与整合交接
- 从已核main 9b4d83d7c43c8667041b4eb95ba4c5be47d7b284 建立 research/lebon-r03-sentence-reading-handoff。
- 独立交付3组11完整句，12页PDF及六维逐句字段；不增加原定30条、不冒全书逐句。PDF哈希3d03a809e232e91667fc699dec135e1c1db835a0730599755768781614181283；JSON哈希e4d043de034c650c5e191cac9a1cccb2dfa2325ba0eff2b000fbad785c156d9c。
- 本文件与Todo/HANDOFF形成最后整合交接；本PR正常合并且文件核验后GIT10生效，首轮100/100。未合并/未核验前保持90/100。实际merge SHA及核验通过与否以PR #3的合并记录和验收评论为准，不伪写尚未知的commit。

首轮完成不等于所有历史例证原始史料已核、不等于原始实验数据重算、不等于全书逐页扫描或逐句全覆盖；明确范围内的“未知/条件结论”是研究产物，而未开展标题不算完成。


## PR #3合并后事实补记
main 317f9af7e8cbba0e2e1196d39b8bd18e7fa19673，53文件blob核验零差异；PR #3评论6380325967记录首轮100/100。此为实际结果补记，不抹去上文合并前90状态。

## N01另立阶段
基线为上述main；只深化LB-12证言一致与交流，固定100分见N01-PLAN.md。保留首轮审计/检查文件及其历史SHA；新检查输出CHECKS-N01.json。新结论不是人数单调律，两个实验也不是同一指标的正反票数。
