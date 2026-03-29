---
name: ir-investigation-workbench
description: Investigate security incidents iteratively from alerts, host evidence, IOC, and sample evidence. Use when Codex must triage alerts, build a facts ledger, manage competing hypotheses, track missing evidence, verify relationships between artifacts, and maintain an incident-investigation workbench. Do not use this skill to draft a final customer-facing report; hand off to a dedicated reporting skill only after the case has clearly passed report-readiness checks.
---

# IR Investigation Workbench

这个 skill 只负责调查推进，不负责正式成稿。
默认产物必须是“调查工作台”，而不是客户报告。
只要对证据成熟度仍有疑问，就停留在调查模式。

使用方式：

- 用 [investigation-state-machine.md](./references/investigation-state-machine.md) 先判断当前案件所处状态。
- 用 [working-artifacts.md](./references/working-artifacts.md) 组织当前阶段输出。
- 用 [claim-thresholds.md](./references/claim-thresholds.md) 检查每个强结论是否够格。
- 用 [report-readiness.md](./references/report-readiness.md) 仅判断“是否可以移交给正式报告 skill”。
- 用 `./evals/cases.yaml` 和 `./evals/review-checklist.md` 回看这个 skill 是否越界成稿。

## 核心规则

- 默认产物是 `调查工作台`。
- 用户说“写报告”，不等于案件已经可以成稿。
- 不得在本 skill 中展开正式客户报告结构。
- 不得因为材料很多，就把案件当成已经收敛。
- 不得把弱关联线索硬拼成一条平滑、线性的攻击链。
- 不得把关联样本能力自动写成受害主机已确认行为。
- 不得把文件名、扩展名、路径、业务上下文直接当作漏洞、家族或功能证明。
- 对任何强结论，都要单独过一遍证据门槛。
- 若后续证据削弱了原判断，必须降级或撤回原假设。

## 本地 ATT&CK 数据

本 skill 自带本地 ATT&CK 数据：

- `attack/enterprise-attack-18.1.json`
- `attack/ics-attack-18.1.json`
- `attack/search_attack.py`

做 ATT&CK 映射时优先用本地文件，不要只靠记忆。

建议搜索顺序：

1. 先用 `attack/search_attack.py` 做结构化检索。
2. 已知关键词或 Technique ID 时，再用 `rg` 做快速过滤。
3. 除非必要，不要把整份 ATT&CK JSON 直接载入上下文。

## 工作状态

严格遵循 [investigation-state-machine.md](./references/investigation-state-machine.md)。

本 skill 只有三个状态：

1. `告警接收模式`
2. `调查推进模式`
3. `报告准备模式`

注意：`报告准备模式` 也不是正式报告模式。
它只用于锁定结论、暴露阻塞项、准备移交输入包。

## 基本流程

1. 先判断状态，再写任何实质内容。
2. 先建事实台账，再写假设。
3. 用 [evidence-writing-guide.md](./references/evidence-writing-guide.md) 区分事实、关联支持、推测。
4. 明确保留多条并行假设，不要提前收束成单一路径。
5. 每个关键结论都要写明还缺什么证据。
6. 只有在通过 [report-readiness.md](./references/report-readiness.md) 后，才允许建议移交给 `ir-final-report-writer`。

## 各状态允许输出

### 告警接收模式

只允许输出：

1. `当前已确认事实`
2. `当前不能确认的关键点`
3. `下一步调查方向`
4. `待补充证据清单`

### 调查推进模式

使用 [working-artifacts.md](./references/working-artifacts.md) 的调查工作台结构，只允许输出：

1. `事实台账`
2. `工作假设`
3. `待验证关键点`
4. `证据缺口`
5. `下一步动作`
6. `当前禁止下结论项`
7. `当前仅能保守表述项`

### 报告准备模式

只允许输出：

1. `已锁定结论`
2. `待锁定结论`
3. `证据映射表`
4. `报告阻塞项`
5. `建议移交给正式报告技能的输入包`

不得在这里直接起草正式报告正文。

## 硬性护栏

- 不得输出 `事件摘要`、`技术分析`、`时间线`、`IOC`、`处置建议` 等正式成稿章节。
- 不得仅凭业务进程派生 shell，就锁定具体漏洞编号或唯一入口。
- 不得仅凭直觉填写 ATT&CK technique ID。
- 不得把未分析的 PHP 文件直接写成 WebShell，也不得把未分析的 ELF 直接写成矿工、后门或辅助程序。
- 不得把持久化、提权、横向移动、凭证窃取、数据外传写成已确认，除非这些阶段各自有独立证据。
- 不得把“同案出现”的多个碎片自动合并成“同链发生”的事实。
- 不得为了让文档好看而隐藏不确定性。
