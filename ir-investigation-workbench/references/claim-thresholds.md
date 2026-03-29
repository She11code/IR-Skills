# Claim Thresholds

Use this file to decide whether a conclusion is strong enough to write.

If the threshold is not met, downgrade the wording or move the point into `待补充信息清单`.

## Entry Vector / Vulnerability

Allowed as confirmed only when at least one is true:

- There is direct exploit evidence, such as request logs, payload traces, exploit artifacts, or vendor/customer confirmation tied to the actual system.
- The vulnerable component/version and attack path are confirmed by reliable evidence, not just guessed from the application name.

Not enough by itself:

- A process tree starting from a business process
- A path that looks like a web app path
- The fact that a product is known to have had historical vulnerabilities

Safe wording:

- `初始访问与 Web 应用运行上下文高度相关，但具体漏洞利用路径仍待进一步确认。`
- `当前不能仅凭现有进程链确认具体漏洞编号。`

## Malware Family / Sample Function

Allowed as confirmed only when at least one is true:

- Static or dynamic analysis supports the classification
- A trusted detection source supports the classification
- Strong intelligence or sandbox correlation ties the sample to known behavior

Not enough by itself:

- Filename or extension
- Raw ELF / PHP format
- One hash without supporting intelligence

Safe wording:

- `该文件当前更适合作为待分析样本，不宜直接写成具体家族。`
- `结合关联样本和行为证据，可判断其与挖矿活动高度相关。`

## Sample-To-Host Closure

Allowed as confirmed only when:

- The actual host file was preserved and hashed, or
- There is another strong artifact that closes the gap

Not enough by itself:

- A similar filename
- A download URL that resembles a later sample
- A missing original runtime file

Safe wording:

- `当前无法将现场运行对象与关联样本逐一做哈希级闭环对应。`

## Persistence

Allowed as confirmed only when there is victim-side evidence of:

- cron / crontab item
- systemd / init.d / autostart item
- startup artifact
- explicit registration or restart behavior on the victim

Not enough by itself:

- Sandbox writes
- Sample capability descriptions
- Generic suspicion

## Privilege Escalation

Allowed as confirmed only when there is evidence of:

- sudo / su / privilege transition
- root-context malicious behavior
- local exploit or escape trace

Not enough by itself:

- The account could have elevated
- The container ran with a powerful user

## Lateral Movement

Allowed as confirmed only when there is evidence of:

- cross-host authentication or execution
- SSH / SMB / remote management use
- propagation or access to another system

Not enough by itself:

- external network activity
- internal network reachability
- generic scanning risk

## Credential Theft

Allowed as confirmed only when there is evidence of:

- `/etc/shadow`, hashes, tokens, secrets, SSH keys, password dumps, or credential export

Not enough by itself:

- reading `/etc/passwd`, `/etc/group`, `/etc/shells`

## ATT&CK Technique IDs

Allowed as confirmed only when the behavior is specific enough to justify a technique-level mapping.

Not enough by itself:

- a broad suspicion like `it looks like shell execution`
- a desire to make the report look complete

Safe wording:

- `从 ATT&CK 角度更适合映射到 [tactic]，暂不建议下钻到具体 technique ID。`
