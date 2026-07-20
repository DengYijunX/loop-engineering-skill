# Loop Engineering Skill

一个可复用的 Codex Skill，用于设计、执行、评估和治理可量化、可复现、可审计的工程优化循环。

它适合优化 AI 提示词、检索策略、评审器、数据集、算法规则和软件系统行为。核心目标不是简单地“多试几轮”，而是让每一轮实验都能回答一个明确问题，并留下足以支持接受、拒绝或继续调查的证据。

## 核心原则

- 先明确决策目标，再修改系统。
- 固定评估合同后再比较基线与候选版本。
- 每轮只设置一个主要变量。
- 提前定义通过条件、保护指标和回滚条件。
- 区分生成策略、产品标准、标注、指标、评审器、代码和数据覆盖问题。
- 保留失败轮次和原始证据，不只汇报最佳结果。
- 系统冻结后才运行 Holdout，并且每份 Holdout 只使用一次。
- 涉及重要后果时，由人类完成最终批准。

## 适用场景

- 优化 LLM 提示词或生成策略
- 提升信息抽取、分类、问答或检索质量
- 建立 AI 自动评审与人工复核流程
- 校准产品规则、标注标准和评估指标
- 比较算法、模型、解析器或配置版本
- 设计开发集、回归集和 Holdout 验证
- 审计一个现有迭代流程是否存在数据泄漏或指标漂移

## 安装

将仓库克隆到 Codex 的个人 Skill 目录：

```bash
git clone https://github.com/DengYijunX/loop-engineering-skill.git ~/.codex/skills/loop-engineering
```

重新启动 Codex 或刷新 Skill 列表后即可使用。

## 调用

在任务中明确引用：

```text
使用 $loop-engineering 为这个 AI 摘词功能设计一套可量化的优化循环。
```

也可以用于审计已有流程：

```text
使用 $loop-engineering 检查当前实验是否具备可比较的基线、固定指标和有效 Holdout。
```

## 标准流程

```mermaid
flowchart TD
    A[明确决策目标与范围] --> B[冻结评估合同]
    B --> C[建立可复现基线]
    C --> D[提出可证伪假设]
    D --> E[执行单变量候选实验]
    E --> F[自动评估与人工复核]
    F --> G[定位主要根因]
    G --> H{是否满足预设门槛}
    H -->|是| I[接受并更新当前最佳版本]
    H -->|否| J[拒绝或转人工判断]
    I --> K{是否达到停止条件}
    J --> K
    K -->|否| D
    K -->|是| L[冻结完整系统]
    L --> M[一次性 Holdout 验证]
    M --> N[形成最终审批报告]
```

评估合同至少包括：

1. 产品标准
2. 标注标准或参考答案
3. 评审规则与评审器配置
4. 指标定义
5. 接受条件与阈值
6. 数据集版本和切分清单

任何评估层发生变化后，都应重新建立基线，不能直接把新旧分数放在同一尺度上比较。

## 仓库结构

```text
loop-engineering-skill/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── evaluation-and-holdout.md
│   ├── governance.md
│   └── templates.md
└── scripts/
    ├── test_validate_round_record.py
    └── validate_round_record.py
```

- [`SKILL.md`](SKILL.md)：Skill 的核心行为规则和完整流程。
- [`governance.md`](references/governance.md)：标准、标注、指标、评审器和接受策略的版本治理。
- [`evaluation-and-holdout.md`](references/evaluation-and-holdout.md)：评估层次、可比性要求与 Holdout 规则。
- [`templates.md`](references/templates.md)：Campaign、单轮实验和最终审批报告模板。
- [`validate_round_record.py`](scripts/validate_round_record.py)：检查轮次记录是否完整、一致并且不含敏感信息。

## 校验轮次记录

先根据模板填写一份完整的轮次记录，然后执行：

```bash
python scripts/validate_round_record.py path/to/round-record.md
```

机器可读输出：

```bash
python scripts/validate_round_record.py path/to/round-record.md --json
```

运行校验器测试：

```bash
python scripts/test_validate_round_record.py
```

校验器会检查必要章节、评估合同版本、变量声明、决策一致性、Holdout 使用规则、未填写占位符和常见密钥格式。它负责结构与治理检查，不能替代对实验结论的语义评审。

## 推荐产物

一次完整的 Loop Engineering Campaign 应保留：

- 版本化评估合同
- 数据集清单与切分记录
- 可复现的基线产物
- 每轮不可变实验记录
- 原始输出与标准化结果
- AI 评审、人工复核与校准证据
- 版本对比和接受决策
- Holdout 报告
- 当前最佳版本指针

## License

本仓库暂未声明开源许可证。在添加许可证前，默认保留所有权利。
