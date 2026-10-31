# R01-V｜S191出版社链接污染的可重现修复单（2026-10-31）

## 发现

原S191源卡 `type=Goldie_edited_Reception_of_Locke_Politics_volume2_publisher_table_of_contents` 的**历史错误URL**为

`https://www.routledge.com/The-Enlightenment-in-America-1720-1825-Vol-2/Torre/p/book/9781003552109`

这条 URL 的路径名属于**Jose R. Torre** 的《The Enlightenment in America, 1720-1825 Vol 2》，但ISBN `9781003552109` 实际属于 **Mark Goldie (ed.) 《The Reception of Locke's Politics Vol 2: From the 1690s to the 1830s》**。Routledge搜索结果给Goldie正确规范地址：

`https://www.routledge.com/The-Reception-of-Lockes-Politics-Vol-2-From-the-1690s-to-the-1830s/Goldie/p/book/9781003552109`

另核Torre卷2实际出版社页ISBN `9781003551683`： `https://www.routledge.com/The-Enlightenment-in-America-1720-1825-Vol-2/Torre/p/book/9781003551683`。

## 修复动作

1. 原位只修订 `01-sources/source_cards.json` 中 **S191.url** 为Goldie规范地址，保留S191 ID，更新read_scope、supports、does_not_support，使S191引用的旧R01-M研究卡及交叉矩阵不会失联。
2. 在新S258登记链接纠错的官方索引证据及纠错发现，不把S258与S191计成两个学术来源；**未冒称已读完整出版社文集**。
3. 旧R01M研究卡仍以S191指向正确Goldie卷2的1705目录，`published_adversarial_reception`的证据等级仍是**现代编者书目/原始小册子未读**，不因更正而被升级或被静默抹去；此页保留完整旧链接便于追索错误。

## 限度

Routledge网页直接打开仍出现403；官方搜索索引确实有The Rehearsal 1705具体期数和匿名An Essay upon Government 1705，但不等于1705原始文本全文读过，也不证明1705是最早唯一公开反驳。其他洛克史料和卡片没有在此次被暗改。