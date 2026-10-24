# 可复现性与已运行范围

运行 `python tools/render_reader.py` 从 annotations.json 生成首批PDF和阅读图，需Python、ReportLab与系统字体DejaVu Sans；未下载运行外部项目源码。生成日期参数为本批固定日期，后续批次须改标题和范围，不把首10条脚本称完整30条渲染器。

本次Python 3.12.14；ReportLab 4.4.9。PDF使用STSong-Light CJK CID字体和嵌入DejaVuSans，实际经pdftoppm与逐页图片查看，不以文字提取代替视觉检查。

`python tools/extract_primary.py /path/to/cache` 要求缓存含S01原始primary-fr.html，生成项目段元素。原始文件须按SOURCES所列hash核查。最终索引另作标题/章节分类说明；不静默替换已冻结ID。网图采用系统Graphviz，运行`dot -Tsvg 04-visuals/argument-network.dot -o 04-visuals/argument-network.svg`，DOT与JSON关系须一致。

完整30条版运行`python tools/render_complete_reader.py`，32页实物；本地完整性检查运行`python tools/validate.py`。不自动开启GitHub Actions。图形关系数据为主，DOT/SVG用于分图；.canvas仅结构验证，不冒称实际应用导入通过。

修改annotations.json中的结论后须运行`python tools/sync_network.py`再运行validate，避免网图/Canvas保留旧结论；第二批审计曾发现此缺陷并已修复。

句级12页样例运行`python tools/render_sentence_reader.py`。用独立句ID、哈希与段内字符区间校验；不要把示例句数除以未知全书句数伪报百分比。
