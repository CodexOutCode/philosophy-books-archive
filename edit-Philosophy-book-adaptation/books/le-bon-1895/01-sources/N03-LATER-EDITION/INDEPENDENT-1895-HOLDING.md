# N03：有界独立馆藏可得性核查

核查时间：2026-10-24 06:28–06:30 UTC。

## 结果

本轮找到一个新的、可实际打开的独立实体馆藏线索：捷克国家技术图书馆（Národní technická knihovna, NTK）官方页面列出 Gustave Le Bon，Psychologie des foules，Félix Alcan, éditeur, Paris，1895，馆藏号 **St 617**。

- 官方介绍页（实际成功打开）：https://www.techlib.cz/cs/83047-psychologie-des-foules
- 页面所链独立馆藏目录记录（实际点开，但返回 Cache miss）：https://discovery.techlib.cz/nde/fulldisplay?context=L&docid=alma990006204350109902&lang=cs&vid=420CARDS_NTK%3ANTK
- 这是馆方书目与实体馆藏线索，不是已经看见的初版原页。
- 页面将免费 online 阅读导向 Gallica。因禁止重取既有受拒对象及其镜像，本轮**没有点击该 Gallica 链接**，亦没有以 NTK 页面作为绕行入口。
- 页面没有在本轮文本结果中提供馆藏本的扉页或印页80图像；独立目录也未成功读出可用状态。因此不能声称 NTK 本已经验证为初版，更不能据此确认争点数字。

## 精确缺口及可用下一步

仍缺：同一本可独立验证为1895 Félix Alcan初版的（1）扉页照片/扫描和（2）印页80照片/扫描。仅当两者取得，才可以核对 227、其人口分母、552 及印载133%。

可向 NTK 以馆藏号 St 617、目录记录 alma990006204350109902 查询是否可提供这两页馆藏本复制件。本轮仅发现并记录路径，**没有发邮件、提交复制请求、登录或付款**。这是一条可供后续核实的实体馆藏路径，不是已验证可下载的原页获取路径。若本任务仅需有界线上查找，本轮应止于“原页仍待取得”，不要重复无效检索或将后版升级为初版。

## 本轮实际操作与证据分级

1. **NTK官方介绍页：实际打开成功。** 可见出版者、1895年和St 617馆藏号。该网页是本轮最强的新结果。图书原页未取得。正文评论不作为初版数字证据。
2. **NTK独立目录：实际点击，Cache miss。** 记录ID及目标URL已知；没有换路重取，没有宣称现时在架、可借或可复制。
3. **HathiTrust题名搜索：实际打开失败。** https://catalog.hathitrust.org/Search/Home?lookfor=Psychologie+des+foules&type=title&inst= 返回“not accessible via this tool”；未换工具绕行。
4. **Internet Archive的1895年题名API检索：实际打开失败。** 查询 title:(psychologie des foules) AND year:1895，返回“not accessible via this tool”；未换工具绕行。本轮没有取得新IA实体标识。
5. **Penn Online Books目录：搜索结果可见，实际打开超时。** https://onlinebooks.library.upenn.edu/webbin/book/lookupname?key=Le+Bon%2C+Gustave%2C+1841-1931 的索引结果仅给1896、1899、1900、1911等HathiTrust后版线索；不能当作1895初版可得证据，亦不能推论HathiTrust绝无1895本。
6. **British Museum历史阅读室书目：仅搜索索引内容可见。** 索引给印页121条目“CROWDS. Le Bon (G.) Psychologie des foules. 1895. 8°. 2238. a. 23.”；这是第二条历史馆藏线索，不是当前馆藏可得证据。实际打开该历史目录PDF失败，理由为文件40943458字节太大。该文件是另一本历史目录，不是被禁的Le Bon扫描件；未另行下载或读取。URL：https://upload.wikimedia.org/wikipedia/commons/9/92/List_of_books_forming_the_reference_library_in_the_reading_room_of_the_British_museum_%28IA_listofbooksformi00brit%29.pdf
7. **CiNii记录BC02375148：搜索索引可读，实际打开Cache miss。** https://ci.nii.ac.jp/ncid/BC02375148 标题含“1895”，但出版社是JDH Éditions、c2019，同志社所藏为2019版，排除。
8. 其他搜索结果出现UQAM/UQAC电子重排本1905第9版和PUF1963/1971版、Google Books 1896第2版、原书首刊年份标签及二手研究。本轮没有将其当初版证据，亦未再开既有受拒Google Books条目。

## 访问限制及未做事项

- 没有请求 Wikimedia b/b7 的 Le Bon 1895 DjVu page94。
- 没有请求同件 Gallica bpt6k82742z，亦没有打开其镜像。
- 没有重取 Google Books -BJaAAAAcAAJ（先前已429）。通用搜索可能返回这些URL作为索引命中，未点击或下载，未拿索引替代原页核验。
- 没有重做Zlibrary检索、登录、付款、下载客户端或绕限制。
- 没有复查已知1906、1921、1937的IA后版，也没有复查已知CPRS Genève目录。
- 没有写入GitHub或改变任何外部状态。

## 验收建议

本次“有界独立馆藏可得性核查”可以标为完成；N03“1895初版原页核对”仍未完成。报告不能表述成已穷尽所有馆藏，也不能把新馆藏号计作扉页/印页80的完成证据。
