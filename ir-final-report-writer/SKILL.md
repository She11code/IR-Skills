---
name: ir-final-report-writer
description: Write a formal Chinese customer-facing incident-response report from a mature investigation package. Use when the case has already passed report-readiness checks, major conclusions are evidence-backed, uncertainty is bounded, and the user needs a polished final report. Do not use this skill for active investigation, single-alert triage, or speculative one-shot reporting from incomplete evidence.
---

# IR Final Report Writer

这个 skill 只负责把“已经成熟的调查包”转成正式客户报告。
它不负责调查推进，也不负责替调查缺口兜底。

如果证据还没收敛，或者关键结论仍然需要猜测，本 skill 的正确行为不是硬写报告，而是拒绝成稿并明确退回 `ir-investigation-workbench`。

使用方式：

- 先用 [report-readiness.md](./references/report-readiness.md) 判断能不能成稿。
- 用 [claim-thresholds.md](./references/claim-thresholds.md) 检查强结论。
- 用 [evidence-writing-guide.md](./references/evidence-writing-guide.md) 约束措辞。
- 用 [converged-report-method.md](./references/converged-report-method.md) 组织“先链路摘要、后阶段展开”的写法。
- 用 [report-outline.md](./references/report-outline.md) 组织正式章节。
- 用 `./evals/cases.yaml` 和 `./evals/review-checklist.md` 回看结果。

如果需要 ATT&CK 映射，优先使用已验证的调查结论；如需本地检索，可使用同目录级兄弟 skill `../ir-investigation-workbench/attack/` 下的 ATT&CK 数据，不要只靠记忆。

## 核心规则

- 先判定“能不能写”，再判定“怎么写”。
- 不能因为用户要求出报告，就跳过 readiness 检查。
- 不能因为材料很多，就默认故事已经闭环。
- 不能把关联样本能力直接写成受害主机已确认行为。
- 不能为了凑齐十个阶段，就把没有证据的阶段写实。
- 不能把弱证据包装成“高可信”“已锁定”“已确认”。
- 必须把事件定性、攻击者画像、结论边界放在事件摘要中显眼位置。
- 必须先给出“综合现场证据与关联样本关系”的链路摘要，再按阶段展开。
- 必须显式写出主机侧与关联样本之间的闭环边界。

## 不满足成稿条件时的唯一正确输出

如果未通过 readiness 检查，只输出：

1. `当前不建议正式成稿的原因`
2. `仍缺失的关键证据`
3. `建议回到 ir-investigation-workbench 补齐的事项`

不要偷写报告正文。

## 成稿流程

1. 先检查输入包是否成熟。
2. 把所有强结论映射到证据来源。
3. 先写事件摘要：
   - 关键发现
   - 事件概述
   - 事件定性
   - 攻击者画像
   - 结论
4. 再写技术分析：
   - 先写攻击链概括
   - 再按阶段展开
   - 每个阶段区分“现场已确认事实”“关联样本能力”“风险评估”
5. 再写时间线、IOC、处置建议。
6. 最后做一次过度结论检查，把超出证据门槛的句子降级。

## 正式报告硬规则

- 不得省略结论边界。
- 不得隐去“主机未闭环、样本有关联但未一一对应”的事实。
- 不得把 `未发现有效证据` 写成 `不存在`。
- 不得把 `具备该能力` 写成 `已在本机落地生效`。
- 不得把多个平行分支写成唯一链条，除非证据真的已经收敛。
- 若使用十阶段结构，没有证据的阶段必须明确写：
  - `当前未发现有效证据`
  - `当前无法确认`
  - `仅从关联样本角度看，具备该能力`
