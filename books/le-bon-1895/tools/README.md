# 可复现性与已运行范围

运行 `python tools/render_reader.py` 从 annotations.json 生成首批PDF和阅读图，需Python、ReportLab与系统字体DejaVu Sans；未下载运行外部项目源码。生成日期参数为本批固定日期，后续批次须改标题和范围，不把首10条脚本称完整30条渲染器。

本次Python 3.12.14；ReportLab 4.4.9。PDF使用STSong-Light CJK CID字体和嵌入DejaVuSans，实际经pdftoppm与逐页图片查看，不以文字提取代替视觉检查。

`python tools/extract_primary.py /path/to/cache` 要求缓存含S01原始primary-fr.html，生成项目段元素。原始文件须按SOURCES所列hash核查。最终索引另作标题/章节分类说明；不静默替换已冻结ID。网图采用系统Graphviz，运行`dot -Tsvg 04-visuals/argument-network.dot -o 04-visuals/argument-network.svg`，DOT与JSON关系须一致。

完整30条版运行`python tools/render_complete_reader.py`，32页实物；本地完整性检查运行`python tools/validate.py`。不自动开启GitHub Actions。图形关系数据为主，DOT/SVG用于分图；.canvas仅结构验证，不冒称实际应用导入通过。

修改annotations.json中的结论后须运行`python tools/sync_network.py`再运行validate，避免网图/Canvas保留旧结论；第二批审计曾发现此缺陷并已修复。

句级12页样例运行`python tools/render_sentence_reader.py`。用独立句ID、哈希与段内字符区间校验；不要把示例句数除以未知全书句数伪报百分比。

## N01增量
当前完整图为38节点82关系。`render_evidence_map.py`从完整图JSON读取类型边并渲染；`sync_network.py`同步批注节点和Canvas，`validate.py`输出新阶段`05-audit/CHECKS-N01.json`，不能覆盖首轮CHECKS-02历史报告。PDF重生成须重新检查受影响页；不要仅凭相同页数推定排版通过。

`00-control/DELIVERY-MANIFEST.json`是PR #3历史快照；N01清单另存，历史PDF哈希以对应提交和审计为准。


## N02审计输出守卫
当前完整图40节点86关系；验证器默认只打印，不再自动改写审核文件。保存新阶段报告须显式传`--output 05-audit/N02/CHECKS.json`，且目标已存在时拒绝覆盖。所有N02报告独立放入05-audit/N02/；阶段开始历史SHA256清单用于核旧审核文件未变。重渲32页PDF后，本轮实际复核变化的1/9/30/32页，其余28页同尺寸PNG与N01字节一致。


## N04连续句册
`render_institution_reader.py`从独立N04 JSON生成新句册，不覆盖旧11句PDF。`validate_institution_sentences.py`核22句原文、段内序号、字符区间、hash及完整段覆盖，并检旧11句ID不冲突；它不替代自译/论证/视觉独审。报告使用新目录05-audit/N04，已存在路径一律拒写；完整图验证当前42节点88关系。
