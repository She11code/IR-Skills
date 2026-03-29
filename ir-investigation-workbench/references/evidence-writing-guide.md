# Evidence Writing Guide

Use this file to keep the report rigorous and conservative.

## Evidence Tiers

| Tier | Meaning | Typical Sources | Safe Verbs |
| --- | --- | --- | --- |
| Tier 1 | Victim-side confirmed facts | Alert logs, process trees, files, timestamps, screenshots, network logs, EDR, host audit | 已确认、已观测到、现场显示、告警显示 |
| Tier 2 | Correlated sample or intelligence evidence | Sandbox, sample analysis, intel platform, linked hashes, linked IPs | 关联样本显示、沙箱行为显示、情报显示 |
| Tier 3 | Reasoned inference | Combined analysis from Tier 1 and Tier 2 | 结合现有证据判断、不能排除、推测其可能 |

## Phrasing Rules

- Use `已确认` only for Tier 1.
- Use `可认定为高度相关` when the same URL, hash, IP, filename, or behavior chain ties the sample to the incident.
- Use `无法确认` instead of `不存在` when evidence is missing.
- Use `存在风险` instead of `已泄露` when exfiltration or credential theft is not proven.
- Use `具备提权条件` instead of `已提权` when the account context could elevate but no elevation trace exists.
- Use `已发生挖矿利用` only when host impact and correlated miner behavior are both strong enough to support it.
- Use `更接近...` or `从现有证据看...` for attacker profile statements that are not fully closed-loop.

## Attack Definition Checklist

When writing `事件定性`, answer these items in one paragraph:

1. `是否已确认入侵`
2. `入口方式是什么`
3. `主要恶意行为是什么`
4. `主要危害是什么`
5. `结论边界在哪里`

Example pattern:

`综合现有证据，本次事件已可定性为一起利用 [入口] 进入 [目标环境] 后，进一步实施 [主要行为] 的入侵事件。其主要危害表现为 [危害]。受限于 [证据缺口]，目前对 [未闭环部分] 暂无法确认。`

## Attacker Profile Checklist

When writing `攻击者画像`, use only behavior-backed dimensions:

- `动机`: 牟利型 / 控制型 / 破坏型 / 疑似情报收集型
- `投放方式`: 自动化 / 批量化 / 手工交互 / 混合型
- `能力特征`: 下载执行、二阶段载荷、持久化、远控、规避分析、资源劫持
- `定向程度`: 暂未见定向投送特征 / 存在针对特定系统的利用痕迹
- `归因边界`: 暂无法归因到具体团伙或组织

Safe example:

`从现有证据看，攻击者画像更接近以牟利为目的的黑产活动，行为链体现出漏洞利用后的自动化投放和二阶段载荷分发特征。结合矿池通信、资源占用和远控关联基础设施，可判断其既有挖矿获利目的，也保留了后续远程控制能力。现阶段暂未发现APT定向攻击特征，亦无法进一步归因到具体团伙。`

## Common Sentence Patterns

### Confirmed Host Fact

`青藤云于 [时间] 记录到明确的异常进程链：[父进程] -> [子进程] -> [行为]。`

### Correlated Sample Capability

`关联样本 [文件名] 的动态行为显示，其会 [行为]，说明该样本具备 [能力]。`

### Evidence Boundary

`需要说明的是，[关键文件/日志] 当前已缺失，因此无法将现场实际运行对象与关联样本逐一做哈希级闭环对应。`

### Conservative Inference

`但从 [事实1]、[事实2] 和 [事实3] 的一致性看，现有判断已具有较强可信度。`

### Converged Chain Summary

`综合现场证据与关联样本关系，本次攻击链可概括为：...`

Use this only when the case has genuinely converged enough for a final report.

### Parallel Branches

`一方面 ...；另一方面 ...。`

Use this when execution, delivery, or later-stage behavior truly has multiple evidenced branches.

### Attacker Profile Boundary

`从现有证据看，攻击者画像更接近 [画像]；但由于 [限制条件]，当前尚无法进一步归因到具体团伙或组织。`

### Missing Lateral Movement Evidence

`当前受害主机现场未直接发现攻击者利用 SSH、SMB、远程管理工具或其他远程执行方式访问内网其他主机的原始证据。`

### Persistence With Only Sample Support

`当前这些持久化动作主要来自关联样本动态分析结果，而不是受害主机现场已直接提取到的原始持久化项。`

## Quality Checklist

- Summary, timeline, IOC, and technical analysis use the same timestamps and identifiers.
- Every high-confidence conclusion is backed by at least one Tier 1 fact.
- Every Tier 2 conclusion is explicitly labeled as correlated sample behavior.
- Every unconfirmed stage is written as `未发现有效证据`, `存在条件`, or `不能排除`.
- `事件定性` and `攻击者画像` appear in the summary, not only in later sections.
- Recommendations match the actual environment and attack path.
- The final report includes a chain summary only if the chain has actually converged.
- Parallel branches are used only when the evidence supports them.
- Missing runtime files or missing host artifacts are reflected as closure boundaries, not hidden.
