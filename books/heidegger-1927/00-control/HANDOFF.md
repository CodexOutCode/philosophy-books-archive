# 接力入口｜《存在与时间》现代汉语译读

**主任务**：[Issue #74](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/74) · **草稿审阅**：[PR #75](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/75)  
**工作分支**：`work/heidegger-sein-und-zeit-modern-zh-2026-11-20` · **目录**：`books/heidegger-1927/`

## 目前确实做了什么

- **R00**：建立目录、词表和 §1 P01 试译。
- **R01**：根据用户“仍有一股味，单凭一段无法管中窥豹”的反馈，重新处理 P01 中文语体，新增**§1 P02—P06 的连续五段试译**。目前可连续阅读六段。
- **R01附加**：另制 §1“无法定义”、§15锤子、§27常人的**非连续译风压力样张**，专门暴露易增译、易失真的地方；**不将其记作完整段落翻译覆盖**。
- 新增 `00-control/STYLE_GUIDE.md`，将用户的“接地气一点，不要学究或AI模板腔”写成执行规则。

## 接手时只读这些

1. `README.md` → `02-translation/INTRO-01-P01.md` → `02-translation/INTRO-01-P02-P06.md`（先连读，体会有没有连续性）
2. `04-style-tests/R01-STRESS-TEST.md`（另看不同难度是否读着别扭）
3. `00-control/STYLE_GUIDE.md` 和 `03-terms/TERMS.md`（风格、术语）
4. 需要校勘时再打开 `01-sources/SOURCE_POLICY.md` 与 `00-control/FLOW.md`

## 下一轮 R02

1. **先处理 §1 三条成见，完成至少一个论证难段的正式逐句初译**：不可让生活例子混进原著译文。
2. 审核 P01—P06：`Übermalungen` 的“涂抹/覆盖”力度、`Dogma` 的批评语气、P06“先问存在再解释古代存在论”的关系；补原典版本锚点与古希腊引文校正。
3. 让初读者不看注释复述六段的发展脉络；若读者读不下去，抓具体句子修改，**不能虚报已经完成真人盲读**。
4. 试点形成稳定文字感觉后继续原书顺序；跨章节样张继续只承担压力测试，不抢正式进度。

## 避免重复错误

保留“存在/存在者”区别；自然中文不等于删论证或一律变短句；有时作者自己绕，不要替他擅自变成简洁断言。避免每段“说白了、不是……而是……、这意味着”三连模板。**不启用 GitHub Actions/CI**；沿当前 Draft PR 审阅，暂不并主线。
