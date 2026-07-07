

# 短视频商业内容决策引擎 · Agent与Skill设计

## 1. 文档定位

本文档承接：

《短视频商业内容决策引擎 · Pipeline详细设计》

定义系统中的 AI Agent 职责边界，以及 Codex 工程开发所需 Skill 体系。

核心原则：

> Agent负责业务任务执行，Skill负责固化执行方法，Pipeline负责控制整体流程。

三者关系：

```
Pipeline
    ↓
调用Agent
    ↓
Agent使用Skill
    ↓
生成Artifact
```

Agent设计必须先明确边界、输入、输出和人工审核点，避免让单个Agent承担整个业务闭环。citeturn0search0

---

# 2. Agent总体设计原则

## 2.1 不设计超级Agent

禁止：

```
万能AI Agent
输入产品
自动完成全部工作
```

原因：

- 上下文过大
- 责任不清晰
- 难以测试
- 难以优化

采用：

```
多个专业Agent
+
Pipeline编排
```

---

# 3. Runtime Agent体系

## 3.1 Product Analyst Agent

职责：

理解产品。

输入：

```
Product Artifact
```

输出：

```
Product Insight Artifact
```

能力：

- 提取卖点
- 分析用户
- 分析场景
- 提取营销机会

禁止：

- 生成最终脚本
- 修改产品数据

---

## 3.2 Pattern Strategist Agent

职责：

选择最佳视频拍法。

输入：

```
Product Insight
Pattern Library
```

输出：

```
Pattern Recommendation
```

能力：

- 拍法匹配
- 案例参考
- 风险判断

---

## 3.3 Creative Director Agent

职责：

生成创意方向。

输入：

```
Product Insight
Pattern
```

输出：

```
Creative Direction
```

负责：

- 内容角度
- 情绪设计
- 故事方向

---

## 3.4 Script Writer Agent

职责：

生成脚本。

输入：

```
Creative Direction
Pattern
```

输出：

```
Script Artifact
```

约束：

必须遵守：

- Script Schema
- 平台规则
- 产品事实

---

## 3.5 Storyboard Director Agent

职责：

拆分镜头。

输入：

```
Script Artifact
```

输出：

```
Storyboard Artifact
```

能力：

- 镜头规划
- 摄影语言
- 节奏控制

---

## 3.6 Production Planner Agent

职责：

决定生产方式。

输入：

```
Storyboard
```

输出：

```
Production Package
```

判断：

```
实拍
AI生成
混合
```

---

# 4. Agent之间的数据传递

禁止：

Agent之间直接传递自然语言。

必须：

```
Agent A
 ↓
Artifact
 ↓
Schema Validation
 ↓
Agent B
```

这样保证：

- 可追踪
- 可复现
- 可测试

---

# 5. Review Agent体系

## 5.1 Script Review Agent

检查：

- Hook强度
- 产品匹配度
- 转化逻辑
- 平台风险

输出：

```
Review Report
```

---

## 5.2 Production Review Agent

检查：

- 镜头可执行性
- AI生成风险
- 素材需求完整性

---

# 6. Codex Skill体系设计

Skill不是业务Agent。

Skill用于约束Codex开发行为。

---

# 7. 核心开发Skill

## 7.1 architecture-review Skill

用途：

架构变更审核。

规则：

新增模块前检查：

- 是否符合Master Design
- 是否重复建设
- 是否破坏数据流
- 是否影响Pipeline

---

## 7.2 schema-first Skill

用途：

约束开发顺序。

规则：

必须：

```
Schema
 ↓
Example
 ↓
Validator
 ↓
Code
```

禁止直接写业务逻辑。

---

## 7.3 pipeline-development Skill

用途：

开发Pipeline。

要求：

每个Pipeline必须包含：

```
manifest
schema
processor
validator
test
```

---

## 7.4 artifact-management Skill

用途：

管理中间产物。

规则：

- Artifact必须版本化
- 禁止覆盖历史结果
- 必须记录来源

---

## 7.5 test-first Skill

用途：

测试驱动开发。

流程：

```
定义验收标准
 ↓
写测试
 ↓
实现
 ↓
验证
```

---

# 8. Agent与Skill边界

## Agent负责

```
业务判断
内容生成
分析推理
```

## Skill负责

```
执行规范
开发流程
质量约束
```

## Pipeline负责

```
任务编排
状态流转
Artifact传递
```

---

# 9. 最终系统形态

```
用户
 ↓
Pipeline Engine
 ↓
Specialized Agent
 ↓
Artifact
 ↓
Review Gate
 ↓
Next Pipeline
```

开发侧：

```
Master Design
 ↓
Architecture
 ↓
Schema
 ↓
Skills
 ↓
Codex
 ↓
Code
```

---

# 10. Codex执行原则

Codex不是架构决策者。

Codex职责：

- 根据设计实现
- 遵循Skill规则
- 完成测试
- 修复问题

禁止：

- 自行改变业务模型
- 自行增加Agent
- 自行调整Pipeline

本文档定义AI能力如何进入系统，以及Codex如何安全执行工程建设。