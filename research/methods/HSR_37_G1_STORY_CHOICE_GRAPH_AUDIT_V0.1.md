# 第十阶段｜3.7 结构化任务数据验证：选择分流/汇合、剧中人物实例与取证边界 v0.1

**审计日期**：2026-10-21。**核查来源**：[DimbreathBot/TurnBasedGameData](https://github.com/DimbreathBot/TurnBasedGameData)公开游戏数据提取，锁定 commit `74a7b96fba32f00cf495a5c00b0311bd02207aaf`；直接通过 GitHub 文件接口读取 JSON（另对四个关键文件用 `?ref=74a7b96fba32f00cf495a5c00b0311bd02207aaf` 再读确认，不是仅凭网页描述）。  
**证据状态**：✅ **G1-structural（上述第三方提取仓库在指定快照中确实包含所列游戏任务流程字段，且本轮逐项读过）**；❌ G1-text（尚未建立 `TalkSentenceID -> TalkSentenceConfig -> TextMapCHS/EN` 对应句）；❌ G0（没有实机画面）。第三方提取仓库本身未由官方认证，G1只证明此公开资源快照的局部结构，不声称独立验证游戏运行效果。主线标题的具体对应仍需任务表/实机定位。

## 0. 取样范围（防止伪称穷尽）

- 实际枚举 `Story/Mission/1043700` 等 9 个目录、**17 个**该组中小型 `Story10437*.json` 文件，并读取其 `OnStartSequece`、`TaskList`、`PlayOptionTalk`、`WaitCustomString`、`TriggerCustomString`、`PlayTimeline` 与 `CreateCharacterList`；
- 在这 17 个选定 Story 文件中找到 **7 组选项菜单、20 个选项条目**，但这只是采样到的 `Story/Mission` 文件，不覆盖 `Story/Discussion/Mission`、镜头可播放资源、任务逻辑和全版本，也**不等于 3.7 总共只有 20 个选项**；
- 进一步**实际读取** 3 个有代表性的 Discussion 文件：`DS104370301`、`DS104370410`、`DS104371101`；这些另含多组问答、按选择播放不同片段、显式循环等。**不是全部 Discussion 穷尽审计。**
- 从本轮 `Story104370211.json` 能定位黑塔/螺丝咕姆/Lykos 同一演出对象集合；从 `DS104370301.json` 可定位昔涟、男女主角与 `HeartofDemiurge` 对象。但“在初始化列表里”**不保证都在最终镜头出声，也不证明其伦理意图**。
- 2026-10-21 官方非实机剧情综述和任务社区转录只用于**语境旁证**；G1 的发现完全依赖该提取资源快照，不拿社区同源复述给 G1 增加权重。

## 1. 已核的程序层具体分支（可逐号复现）

### S1｜`Story104370701`：三条明确局部演出分叉，再汇合

来源：[固定版本文件](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Mission/1043707/Story104370701.json)。

初始化 `Screwllum_00_C00`、`TheHerta_00_C00`、男女开拓者两选一的资源角色、`DanHengPT_00_C00`、`Evernight_01_C00`、`Cyrene_00_C00`；这**不代表**同时有两个主角。

```text
146785312 -> Wait TalkSentence_146785313 -> Story10437070102.playable --+
146785315 -> Wait TalkSentence_146785316 -> Story10437070103.playable --+--> ALL_TALK_END -> EndPerformance
146785318 -> Wait TalkSentence_146785319 -> Story10437070104.playable --+
```

这是【不同**演出路径**，共同结束状态】的反例；不能把三条选项假装为同一台词，也不能根据不同 playable 文件名推断产生不同宇宙结局。是否不同镜头/台词/持续记忆，需要拿到 timeline 内部内容、录屏或持续任务变量。

### S2｜`Story104370001`：第一组选三条不同演出，第二组直接同触发汇合

来源：[固定版本文件](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Mission/1043700/Story104370001.json)。

- 第一组：`146782346/349/352` 三个选项分别触发 `TalkSentence_146782347/350/353`，播放 `Story10437000102/03/04.playable`，再统一触发 `TalkSentence_146782355`。
- 汇合演出 `Story10437000105.playable` 后，第二组 `146782361/362/363` **都**触发 `TalkSentence_146782364`，再播放 `Story10437000106.playable` 并结束。
- 观察：**同一演出文件中**可以同时存在“局部分流”和“选项直接汇合”，不能用“游戏选择有无后果”单一指标概括全部。

### S3｜`DS104370301`：具有德谬歌心脏对象的多轮选择图

来源：[固定版本文件](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Discussion/Mission/1043703/DS104370301.json)。

`CreateCharacterList` 含 `Cyrene_00_C00` 与 `HeartofDemiurge_00_C00`，`PerformanceType="D"`，不是纯由二手评论猜出这两个名字存在于同一演出资产初始化表。

```text
第一组（3）：146786004/005/006 -> 共同 TalkSentence_146786007
  |
  v
第二组（3）：
  146786019 -> TalkSentence_146786025 ------------------------+
  146786020 -> TalkSentence_146786021 -> DS10437030103.playable --+
  146786022 -> TalkSentence_146786023 -> DS10437030104.playable --+ 
       汇合 -> DS10437030105.playable -> EndPerformance
```

- **硬支持**：第二组至少两条可进入不同 `PlayTimeline` 路线，然后触发共同后继。
- **严格限制**：这仍然是**开拓者的 UI 答复/演出结构**，不是`HeartofDemiurge`“拥有或没有自由意志”的机器判定。即使二者同场，也不能把玩家选择嫁接为德谬歌自主同意牺牲的直接证据。

### S4｜`DS104370410`：循环询问、多话题可访问，与最终收束

来源：[固定版本文件](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Discussion/Mission/1043704/DS104370410.json)。

- `OnStartSequece[1]` 具 `IsLoop: true`，`PlayOptionTalk.HideSelected: true`。
- 第一组选项 `146792407` 与 `146792411` 分别触发 `TalkSentence_146792408`、`146792412` 并播放两条不同讨论片段后**返回**同一选择节点 `Wait_Option_104370410_492`。
- 第三条 `146792415` 触发 `TalkSentence_146792416` 后进入连续演出，再经后续多轮 `3/3/3` 的对话汇合、结束。
- **研究价值**：不是所有选项图都是二叉的自由/不自由；**允许探索的局部循环，与在推进剧情时保持一个固定收束**并不矛盾。
- 需注意 `IsLoop` 的实际运行解释还受任务内其他脚本、隐藏条件和 `HideSelected` UI 行为影响；本轮只作静态数据解读。

### S5｜`Story104370211`：黑塔、螺丝咕姆、来古士 Lykos 的演出资源关联

来源：[固定版本文件](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Mission/1043702/Story104370211.json)。

有 `TheHerta_00_C00`、`Screwllum_00_C00`、`W4_Male_Lykos_C00` 和八个左右 `GeniusSignal` 道具实例、`EtchAnchor`。以 `Story10437021101.playable` 后接 `EndPerformance`；本文件**未找到 PlayOptionTalk**。不能据此宣称该角色在其他剧情段均没有选择或台词，也不能据此核实赞达尔所有身份层级。

### S6｜`Story104370703`、`Story104370606`、`Story104371318`：同触发的几种变体

- [`Story104370703`](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Mission/1043707/Story104370703.json)：第一组三个选项 `146785504/505/506` 共用 `TalkSentence_146785507`；第二组四个选项 `146785513/514/515/520` 共用 `TalkSentence_146785516`。
- [`Story104370606`](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Mission/1043706/Story104370606.json)：两个选项 `146782910/911` 共用 `TalkSentence_146782912`。
- [`Story104371318`](https://github.com/DimbreathBot/TurnBasedGameData/blob/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story/Mission/1043713/Story104371318.json)：两个选项 `146789509/510` 共用 `ALL_TALK_END`。
- 它们展示的是此**文件中的后继触发汇合**。仍不可说所有选项显示出的角色反应完全一样。

## 2. 两个必须撤回的捷径结论

**错误捷径甲：“有多个选项 ⇒ 宇宙历史必然分叉。”**  
在 S1/S3 等例子里分叉仅持续到某个共同触发事件；从可见的叙事程序无法推出永久因果分支。另一方面，它不等于“用户话语无意义”——表达态度、关系瞬间、局部镜头也可能是意义载体。

**错误捷径乙：“所有路径最终一致 ⇒ 角色根本没有选择自由。”**  
这种推理把 `local narrative branch`、`persisted game state`、`diegetic character autonomy` 和 `ethical validity of consent` 四件不同事情偷换成一个命题。尤其德谬歌在3.7后半段的两难是否构成自主，应该核她**了解后果吗、能说不吗、有无可行第三条路、是谁设置缺口**，而不是拿任何开拓者对话三选一来下定论。

## 3. 案例对照图：谁决定什么？

```mermaid
flowchart LR
  N["博识尊：宏观演算/问题"] --> H["黑塔：接轨和改写行动"]
  Z["赞达尔：改写或重置实验目标"] --> X["权杖/铁墓：技术与危机"]
  H --> X
  X --> D["德谬歌与翁法罗斯生命：承受条件、回应和选择"]
  D --> F["回到过去/未来开放等具体后果"]
  P["玩家：UI选择"] --> L["局部PlayOptionTalk与Timeline"]
  L -. "不等同，也不直接推出" .-> D
```

**严格说明**：图内宏观因果是**研究解释框架**，仅 `P→L` 的示例节点得到本轮G1结构直接支持；其余实质需任务原文/多方证据核查，不能借代码图擅自升级。

## 4. 复核和复现方式

- 数据快照：`https://github.com/DimbreathBot/TurnBasedGameData/tree/74a7b96fba32f00cf495a5c00b0311bd02207aaf/Story`
- 具体文件：使用上面各个锁定 commit 的直接 GitHub 链接。
- 本轮核查流程：取 JSON → 解析 `OnStartSequece[*].TaskList` → 搜 `$type=RPG.GameCore.PlayOptionTalk` → 记录 `OptionList[*].TalkSentenceID` 和 `TriggerCustomString` → 找后续 `WaitCustomString` / `PlayTimeline` / `TriggerCustomString` → 画局部可达图；不读取抽象想象出来的对话。
- 缺少跨 `TextMapCHS.json`/英语及 `TalkSentenceConfig` 的桥接；它们体积较大，当前 GitHub 读取接口未直接完成跨表检索。下一阶段须以脚本本地提取少量 hash 键，**不宜复制整章版权台词入仓库**。
- 若游戏官方版本脚本与 `74a7b96fba32f00cf495a5c00b0311bd02207aaf` 不符，需要定位游戏 v3.7 当期的数据 commit 和版本差分。对“这个样本图”当前可复现，对“首发3.7所有玩家分支效果”尚不可断言。

## 5. 与旧结论的关系

此前 [v0.3](../deep-dives/HSR_NOUS_AMPHOREUS_AGENCY_AND_PERSONA_V0.3.md) 和 [scene claim ledger](HSR_AMPHOREUS_NOUS_SCENE_CLAIMS_V0.1.md) 提到博识尊问答 **5/5/2**，来自 G2 社区逐句转录。**本次没找到这段对应的 `PlayOptionTalk` 脚本，不能把 S1-S6 任意一组数据强行说成“这就是博识尊5/5/2问答”。** 很可能需要更完整任务文件或 playable 内部文字数据；现阶段标记 `N-37-5/5/2 = G2, G1 pending`。

### 当前研究可验证状态

- **G1 结构：达到局部通过**——固定快照的 4 份关键 `Story/Discussion` JSON 有直接回查且显示可复现的节点与选项ID；17个 Story 文件采样可检查。
- **G1 中文/英文原句与博识尊准确对应：未通过**。
- **G0 游戏版本、字幕、分支实测：0**。
- 原《翁法罗斯》哲学论证：新的技术证据帮助**限制**过度推论，未证明任何星神/居民在伦理上已获自由或已被剥夺自由。


## 6. 更新记录：更强的目标性证据已找到

以上 S1—S6 依然是**可复现的不同场景分支取样**，但“尚未找到博识尊 5/5/2 的程序节点”已在同一研究日被新的精准检索推进，**不能再当成当前状态**。真正对应博识尊问题的文件已定位为 [`Story/Discussion/Mission/1043708/DS104370851.json`](https://github.com/DimbreathBot/TurnBasedGameData/blob/02b00aadbf73627920ce07e3254f939008f5fb8e/Story/Discussion/Mission/1043708/DS104370851.json)。

使用固定 4.0.0 和 4.2.0 历史 commit **独立回查**后，已验证该段实际有完整 **2/5/5/2/2** 五组、16个选项：前四组分别在该 JSON 内同触发，最后一组先走两条不同 playable 再共同合流。详见 [v0.7](../deep-dives/HSR_NOUS_AMPHOREUS_SCRIPT_BRANCHES_V0.7.md) 与 [结构机器记录](HSR_NOUS_1043708_SCRIPT_PROOF_V0.1.json)。

**证据评级**：3.7 主线目标段落的选择数量、`TalkSentenceID`、`TriggerCustomString`、`06/07.playable` 路线 = **局部 G1-structure**；具体中文和英文台词哈希及说话者、可播放镜头/语音、2025首发版本、实机 G0 **仍未完成**。本文件其它示例不能再被误称为博识尊本人问答对应的脚本。
