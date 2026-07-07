# 短视频商业内容决策引擎 · Schema规范设计

## 1. 文档定位

本文档承接：

《短视频商业内容决策引擎 · 总控文档》

《短视频商业内容决策引擎 · 领域模型与数据结构设计》

目标：

将领域对象转换为工程可验证的数据契约。

Schema 是业务模型与软件系统之间的正式接口，用于定义数据结构、字段约束和版本演进规则。

JSON Schema 用于描述 JSON 数据结构和验证数据是否符合约束，是后续 API、Pipeline、AI Structured Output 的基础。citeturn0search2

---

# 2. Schema设计原则

## 2.1 单一数据契约

所有核心业务对象必须拥有唯一 Schema。

禁止：

- 不同模块自行定义字段
- AI 输出自由格式文本
- Pipeline 中隐式传递数据

必须：

```
Input Artifact
        ↓
Schema Validation
        ↓
Processing
        ↓
Output Artifact
```

---

## 2.2 所有Artifact必须包含基础字段

统一基础结构：

```yaml
Artifact:
  id:
  version:
  type:
  status:
  created_at:
  updated_at:
  source:
  metadata:
```

---

# 3. Product Schema

## 3.1 用途

描述输入产品。

## 3.2 核心字段

```yaml
product_id:
name:
category:
market:
target_user:
usage_scenarios:
selling_points:
constraints:
```

状态：

```
draft
approved
archived
```

---

# 4. Product Insight Schema

## 4.1 用途

存储AI分析后的产品洞察。

结构：

```yaml
product_insight:
  pain_points:
  emotional_triggers:
  visual_features:
  demonstration_points:
  recommended_angles:
```

输出必须可追溯到 Product。

---

# 5. Content Pattern Schema

## 5.1 核心知识库对象

Content Pattern 是系统最重要的知识资产。

```yaml
pattern_id:
category:
name:
description:

content_structure:
  - step

hook_templates:
  - template

shot_templates:
  - shot

suitable_products:
  - category

real_shoot_rules:

ai_generation_rules:
```

---

# 6. Script Schema

## 6.1 定义

AI生成的视频脚本标准格式。

```yaml
script_id:
product_id:
pattern_id:

hook:
body:
cta:

scenes:
  - scene_id

score:
  creativity:
  conversion:
  feasibility:
```

要求：

脚本必须关联：

- 产品
- 拍法
- 创意方向

禁止孤立生成。

---

# 7. Storyboard Schema

## 7.1 定义

脚本到镜头的转换结果。

```yaml
storyboard_id:
script_id:

shots:
  - shot_id
    duration
    purpose
    visual
```

---

# 8. Shot Schema

## 8.1 定义

视频生产最小执行单位。

```yaml
shot_id:
objective:
duration:

camera:
  angle:
  movement:

visual_description:
action:

production_type:
  real_shoot
  ai_generate
  hybrid

asset_requirement:
```

---

# 9. AI生成任务Schema

## 9.1 定义

连接镜头和AI视频模型。

```yaml
generation_task_id:
shot_id:
model:
prompt:
reference_assets:
parameters:
status:
```

状态：

```
pending
approved
running
completed
failed
```

---

# 10. Schema版本管理

所有Schema必须版本化。

格式：

```
pattern.schema.v1.json
script.schema.v1.json
shot.schema.v1.json
```

升级规则：

禁止直接修改生产版本。

必须：

```
v1
 ↓
v1.1
 ↓
v2
```

---

# 11. Schema与Pipeline关系

```
Product Schema
        ↓
Insight Pipeline
        ↓
Pattern Matching Pipeline
        ↓
Script Generation Pipeline
        ↓
Storyboard Pipeline
        ↓
Shot Production Pipeline
```

每个Pipeline：

必须声明：

- 输入Schema
- 输出Schema
- 验证规则
- 错误处理

---

# 12. AI输出约束原则

AI不是直接输出最终结果。

流程：

```
LLM Output
    ↓
Schema Validation
    ↓
Business Rule Check
    ↓
Human Review
    ↓
Approved Artifact
```

---

# 13. 后续工程映射

本Schema文档继续驱动：

1. 数据库设计
2. API接口设计
3. Pipeline Engine设计
4. Agent Skill设计
5. Codex工程实现

本文档是业务模型进入软件工程阶段前的最后一层约束。
