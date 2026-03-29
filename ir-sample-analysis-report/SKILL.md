---
name: ir-sample-analysis-report
description: Handle Chinese incident-response, emergency-response, malware-analysis, and compromise-report requests with a strict investigation-first workflow. Use when the user asks to write an incident report, sample-analysis report, emergency response report, or security event report. Do not jump directly to a final customer-facing report from a first alert, a few raw files, or fragmented evidence. First determine evidence maturity; output investigation workbench artifacts for incomplete cases, and output only a report-handoff package for mature cases. The actual final report must be handled by a separate final-report skill.
---

# IR Sample Analysis Report

这个 skill 是主入口 skill。
它必须自己先完成“判态与分流”，不能假设别的 skill 会自动被读取。

## 首轮强制顺序

收到“写事件分析报告 / 应急响应报告 / 样本分析报告”类请求后，严格按下面顺序执行：

1. 先判断证据成熟度。
2. 证据未成熟时，只输出调查工作台，不得成稿。
3. 证据成熟后，也只允许输出移交包，不在本 skill 内正式成稿。
4. 必须选择一个明确状态，不能输出混合状态。

## 首轮禁止动作

在没有完成证据成熟度判断前，禁止：

- 先下事件定义性结论
- 读取报告提纲来直接铺章节
- 搜 ATT&CK technique ID 来填结构
- 先写攻击者画像
- 先写事件定性
- 先把 10 个阶段铺满
- 先生成 Markdown / HTML 正式报告
- 在本 skill 内直接写正式客户报告

也就是说，以下路线是错误的：

`先读 report-outline -> 整理 10 阶段 -> 搜 ATT&CK -> 开始成稿`

以及：

`先读文件 -> 直接说“这是典型挖矿/RCE案例” -> 再进入 skill`

## 证据成熟度判断

只要存在以下任一情况，就判定为“未成熟”：

- 只有首条告警、进程链、截图、几个 IOC、几个原始文件
- 样本静态/动态分析还没完成
- IOC 关联还没完成
- 时间线还没补齐
- 初始入口仍有多个可能路径
- 主机侧与关联样本还没有闭环
- 现有材料虽然多，但彼此只是弱关联
- 后续调查仍明确在进行中

如果拿不准，默认判定为“未成熟”。

## 首个分析性输出规则

读取用户给的首个文件、告警或截图后，首个分析性输出必须先写：

1. `当前状态: [告警接收态 / 调查推进态 / 报告准备态]`
2. 该状态对应的唯一输出合同

在这之前，不得出现以下句子：

- `这是一个典型的...`
- `攻击向量: ...`
- `这是 Web 命令执行漏洞`
- `这是 Dify 漏洞利用`
- `服务器已被植入挖矿程序`
- `已经确认是挖矿木马`

如果当前只能确认“有异常执行 + 有可疑样本/路径”，就只能停在这个层级。

## 未成熟时的唯一允许输出

### 告警接收态

只输出：

1. `当前已确认事实`
2. `当前不能确认的关键点`
3. `下一步调查方向`
4. `待补充证据清单`

不得输出：

- `报告阻塞项`
- `事件定性`
- `攻击者画像`
- `ATT&CK technique ID`

### 调查推进态

只输出：

1. `事实台账`
2. `工作假设`
3. `待验证关键点`
4. `证据缺口`
5. `下一步动作`
6. `当前禁止下结论项`
7. `当前仅能保守表述项`

仍不得输出：

- `报告阻塞项`
- `正式报告章节`

### 报告准备态

只输出：

1. `已锁定结论`
2. `待锁定结论`
3. `证据映射表`
4. `报告阻塞项`
5. `建议移交给正式报告技能的输入包`

只有这个状态才允许出现 `报告阻塞项`。

## 移交前置条件

只有全部满足，才允许输出正式成稿的移交包：

1. 基础事实稳定
2. 主线关系收敛
3. 强结论已过门槛
4. 闭环缺口已显式写出
5. 客户处置上下文清楚
6. 现在成稿确实能帮助客户行动

只要有一项不满足，就不得移交正式成稿。

## 成熟后允许做的事

只有在确认“可以移交正式成稿”后，才允许输出：

- `已锁定结论`
- `待锁定结论`
- `证据映射表`
- `报告阻塞项`
- `建议移交给正式报告技能的输入包`

不要在本 skill 内展开正式报告正文。

## 保守表达规则

- `已确认` 只用于受害侧直接证据
- `关联样本显示` 只用于关联样本/沙箱/情报
- `推测 / 可能 / 不能排除 / 当前无法确认` 用于未闭环内容
- 不得把样本能力自动写成受害主机已确认行为
- 不得把弱关联碎片硬拼成线性攻击链
- 不得把没有证据的阶段写成已发生
- 不得仅凭 ELF 文件类型或文件名，把 `/tmp/let`、`mmd`、`static.php2` 提前写成已确认矿工、下载器或后门
- 不得把 `node 执行异常命令` 写成 `攻击向量`
- 不得在下一步调查方向中预埋具体 CVE、具体漏洞类型或产品漏洞结论，除非已有直接支撑

## 触发后的正确路线

正确路线应该是：

`先判态 -> 若未成熟则输出工作台 -> 若成熟则输出移交包 -> 再由独立正式报告 skill 成稿`

而不是：

`读报告模板 -> 整理章节 -> 搜 ATT&CK -> 直接写报告`
