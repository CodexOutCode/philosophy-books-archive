# Agent B 第四轮｜真实单页JPEG通道、1786题名页与原印p87目视（2026-11-02）

## 重要突破与审计结论

本轮**首次在Agent B本独立分支的证据链中实际打开并肉眼阅读Paderborn 1786作者第二版原书像素**，不是OCR或转录：

1. 原书题名页：在 [题名页原始JPEG](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8078904) 明确看到`Grundlegung zur Metaphysik der Sitten`、`Immanuel Kant`、`Zweyte Auflage`及`Riga, bey Johann Friedrich Hartknoch, 1786`。是馆藏数据库同一数字对象的实际扫描，非现代重排。
2. 原书第25印页：实际打开 [JPEG original / 8078947](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8078947)，可见印刷页号`25`、`Zweyter Abschnitt`；证实服务器提供可核的历史Fraktur页像素。
3. **原书第87印页**：实际打开并直接目视 [JPEG original / 8079009](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079009)，可见印刷页号`87`、`Die Autonomie des Willens als oberstes Princip der Sittlichkeit`。在下方以`Das Princip der Autonomie ...`起句的段落里，清楚读到`der Wille jedes vernünftigen Wesens an sie`以及下行`als Bedingung nothwendig gebunden sey`。关键字**`an sie`**为本轮独立视觉读数，不依赖Orr的单独文字记录。

### A2单侧D3新证据（邻接异文，非本轮四项核心位点）

- 对应原主研究邻接登记：`books/kant-groundwork-1785/01-sources/ADJACENT-SECOND-SECTION-EDITION-LOCI-2026.json` → `X-440-IHR-SIE`；旧状态A1/A2均D1未见。
- 位置：**1786作者第二版原印p87.17**，AA 4:440.21–23。直接目视读法：`an sie`。
- 初版1785据Orr D1为`an ihr`；**没有看到1785第87印页，A1仍D1**。新证明仅是`D3_A2_PRINT87_SINGLE_SIDE`，**不能宣称A1/A2双原印对校已完成**。
- 这个读法改变代词的格/关系，不足以单独证明康德论证在1786年发生重要哲学转向。
- **本次不直接修改PR#38的异文主登记**，仅在PR#51独立报告与独立JSON里记录，供主代理后续按证据升级。

### 关键的边界：p80 / 83 / 84仍然没有看见

已将真正可用的「JPEG original」链接结构核实为`https://digital.ub.uni-paderborn.de/eab/download/webcache/0/{image_id}`：这是从官方页面`JPEG original`可点击链接**实际追到**的来源，不是仅按常识捏造的API格式。其`/1000/`变体也能返回实物页的较小图。

- 原印p80候选Canvas `8079002`，依序推算的JPEG `/eab/download/webcache/0/8079002`以及`/1000/8079002`，**本次直接打开均失败**，未获得此页像素；`Maxime/Materie`、`als/aus`仍只有D1。
- 原印p83候选 `8079005`：同法直接图片及Canvas页面访问失败，**仍BLOCKED**；`Dennoch/Demnach`不升级。
- 原印p84候选 `8079006`：同法直接图片访问失败，**仍BLOCKED**；`aller/allen`、p84.6 `auch`不升级。
- BSB 1785官方manifest、IA替代链仍未交付目标图片；**1785新增D3=0**。
- 原始页87的`8079009`与页25的`8078947`在同一官方manifest序列中，按印页连续编号吻合；但对未见的p80/83/84，**仅可定位候选，绝不声称印页上的内容或真正图片已看见**。

## 可复制操作步骤（确实成功过的路径）

1. 打开 [Paderborn第二版馆藏](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371) 或 [目录](https://digital.ub.uni-paderborn.de/eab/content/structure/8074371)；确认`Zweyte Auflage`，1786、CC BY 4.0。
2. 进入目录中的`Title page`项，点击`JPEG original`，可以看到直接返回的`/eab/download/webcache/0/8078904`和真实旧版题名页。
3. 进入目录中的`87 Die Autonomie...`项，点击`JPEG original`，可以得到`/eab/download/webcache/0/8079009`，图内确有印87和关键`an sie`。
4. 对第80、83、84印页，虽然能够按manifest推定相邻ID，**尚不能从网页检索工具直接打开这些URL**。后续应在有图形化浏览器的环境里由馆藏viewer实际跳页80/83/84，再点击那一页自己的`JPEG original`；只有成功取得图片并人工核读才能升级。
5. 仓库只保存真实图片可复核URI、简短逐字引文、馆藏权利与独立图证登记，不把CC BY扫描图整册重新传GitHub。

## 现场核证条件

- 版本：题名页图像显示1786，Zweyte Auflage；馆藏元数据亦一致。
- 页码：已**实际目视**87、25印号；不是仅由数字图index推定。
- 文字：印87中`an sie`已**实际目视**；对应Orr两版差异第120条的A2侧。
- AA1903的`an sie`在此并不是证据来源，只是不同版本的编辑文字对照。
- 目标原印p80／83／84：**0张新图片实际阅读**。A1/A2目标异文图证仍保持全部BLOCKED。

## 完成度声明

**本轮首次有一处此前两侧均未目视的邻接版间异文（X-440-IHR-SIE）取得A2单侧D3**，另取得同一1786实物扫描的题名页和p25清晰原始图像。原任务四处目标印页仍D1/BLOCKED，不能把这个突破挪作p80／83／84的验收。PR #51仍Draft、PR #38仍Draft未合并、不运行Actions/CI。
