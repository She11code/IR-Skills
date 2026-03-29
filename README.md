# IR Skills

安全事件响应（Incident Response）技能集。

## 概述

本技能集实现了一套**严格分阶段**的安全事件响应工作流，防止在证据不成熟时过早输出正式报告。

### 核心设计原则

- **调查与成稿分离**：调查阶段只输出工作台，不写正式报告
- **证据门槛约束**：强结论必须有足够证据支撑
- **保守表达**：区分"已确认"、"关联样本显示"、"推测"
- **状态机驱动**：明确当前所处状态，只输出该状态允许的产物

## 技能列表

### ir-sample-analysis-report（主入口）

负责判态与分流，是用户请求的入口点。

- 判断证据成熟度
- 未成熟时输出调查工作台
- 成熟后输出移交包

### ir-investigation-workbench（调查工作台）

只负责调查推进，**不负责正式成稿**。

- 构建事实台账
- 管理并行假设
- 追踪证据缺口
- 判断是否可以移交报告skill

包含本地 ATT&CK 数据（enterprise + ics），支持离线检索。

### ir-final-report-writer（正式报告撰写）

把已成熟的调查包转成正式中文客户报告。

- 检查成稿条件
- 组织报告结构
- 确保措辞合规
- 过度结论降级

## 使用方式

### 安装

将本仓库克隆到你的 skills 目录：

```bash
git clone https://github.com/She11code/IR-Skills.git
```

在 AI 助手的配置中引用对应的 `SKILL.md` 文件即可启用。

## 目录结构

```
skills/
├── ir-sample-analysis-report/
│   ├── SKILL.md                    # Skill 定义
│   ├── agents/
│   │   └── openai.yaml            # OpenAI agent 配置
│   ├── references/
│   │   ├── entry-state-machine.md # 入口状态机
│   │   └── output-contracts.md    # 输出合同
│   └── evals/
│       ├── cases.yaml             # 测试用例
│       └── review-checklist.md    # 审查清单
│
├── ir-investigation-workbench/
│   ├── SKILL.md
│   ├── agents/
│   │   └── openai.yaml
│   ├── attack/                     # 本地 ATT&CK 数据
│   │   ├── enterprise-attack-18.1.json
│   │   ├── ics-attack-18.1.json
│   │   └── search_attack.py
│   ├── references/
│   │   ├── investigation-state-machine.md
│   │   ├── working-artifacts.md
│   │   ├── claim-thresholds.md
│   │   ├── evidence-writing-guide.md
│   │   └── report-readiness.md
│   └── evals/
│
└── ir-final-report-writer/
    ├── SKILL.md
    ├── agents/
    ├── references/
    │   ├── report-readiness.md
    │   ├── claim-thresholds.md
    │   ├── evidence-writing-guide.md
    │   ├── converged-report-method.md
    │   └── report-outline.md
    └── evals/
```

## 工作流示意

```
用户请求 ──→ ir-sample-analysis-report（判态分流）
                    │
                    ├─ 未成熟 ──→ ir-investigation-workbench（调查推进）
                    │                    │
                    │                    └─ 反复迭代直到成熟
                    │
                    └─ 已成熟 ──→ ir-final-report-writer（正式成稿）
```

## 核心参考文档

- `claim-thresholds.md` - 强结论的证据门槛
- `evidence-writing-guide.md` - 事实/关联/推测的措辞规范
- `report-readiness.md` - 判断是否可以成稿的检查清单
- `investigation-state-machine.md` - 调查状态机定义

## ATT&CK 数据

`ir-investigation-workbench/attack/` 目录包含 MITRE ATT&CK 数据：

- `enterprise-attack-18.1.json` - 企业矩阵
- `ics-attack-18.1.json` - ICS 矩阵
- `search_attack.py` - 结构化检索脚本

使用方式：

```bash
# 按关键词搜索
python attack/search_attack.py --keyword "web shell"

# 按 Technique ID 搜索
python attack/search_attack.py --id T1190
```

## 数据来源

本仓库包含 MITRE ATT&CK 数据（enterprise-attack-18.1、ics-attack-18.1），使用时需遵守 MITRE 的相关条款。
