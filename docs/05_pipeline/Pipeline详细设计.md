# 短视频商业内容决策引擎 · Pipeline详细设计

## 1. 文档定位

本文档承接：

《短视频商业内容决策引擎 · 软件系统架构设计》

定义系统运行时的核心执行链路。

Pipeline 是系统业务能力落地的核心方式。

每个 Pipeline 都必须明确：

```
Input Artifact
      ↓
Processing Step
      ↓
Validation
      ↓
Output Artifact
```

禁止使用不可追踪的黑盒流程。

---

# 2. Pipeline总体架构

系统整体Pipeline：

```
用户输入产品
        ↓
P01 Product Understanding Pipeline
        ↓
P02 Content Pattern Matching Pipeline
        ↓
P03 Creative Generation Pipeline
        ↓
P04 Script Generation Pipeline
        ↓
P05 Storyboard Pipeline
        ↓
P06 Shot Decision Pipeline
        ↓
P07 Production Package Pipeline
```

每个阶段产生可保存Artifact。

---

# 3. P01 Product Understanding Pipeline

## 目标

将原始产品信息转换为结构化产品理解。

## 输入

```
Product Input
```

## Process

步骤：

1. 产品信息整理
2. 卖点提取
3. 用户分析
4. 使用场景分析
5. 痛点分析

## 输出

```
Product Insight Artifact
```

## 验证

检查：

- 是否存在目标用户
- 是否存在核心卖点
- 是否存在使用场景

---

# 4. P02 Content Pattern Matching Pipeline

## 目标

完成：

产品 → 最适合的视频拍法

## 输入

```
Product Insight
Content Pattern Library
```

## Process

匹配规则：

```
产品类型
+
用户痛点
+
视觉展示能力
+
平台特点
```

## 输出

```
Pattern Recommendation Artifact
```

包含：

- 推荐拍法
- 推荐理由
- 风险提示
- 参考案例

---

# 5. P03 Creative Generation Pipeline

## 目标

从拍法生成创意方向。

## 输入

```
Product Insight
Pattern
```

## 输出

```
Creative Direction Artifact
```

包含：

- 核心卖点
- 内容角度
- 情绪目标
- 用户场景

---

# 6. P04 Script Generation Pipeline

## 目标

生成商业短视频脚本。

## 输入

```
Product
Pattern
Creative Direction
```

## Process

```
生成候选脚本
        ↓
规则检查
        ↓
评分
        ↓
排序
```

## 输出

```
Script Artifact
```

---

# 7. P05 Storyboard Pipeline

## 目标

将脚本转换为镜头语言。

## 输入

```
Script Artifact
```

## Process

拆解：

```
Scene
 ↓
Shot
 ↓
Action
 ↓
Camera
```

## 输出

```
Storyboard Artifact
```

---

# 8. P06 Shot Decision Pipeline

## 目标

判断每个镜头如何生产。

## 输入

```
Storyboard Artifact
```

## 决策模型

```
Shot
 ↓
Production Decision
```

输出：

三种类型：

```
real_shoot
ai_generate
hybrid
```

判断因素：

- 真实性要求
- 产品展示需求
- AI生成可靠性
- 成本

---

# 9. P07 Production Package Pipeline

## 目标

生成最终执行包。

## 输入

```
Storyboard
Shot Decision
```

## 输出

```
Production Package
```

包含：

- 拍摄清单
- AI生成Prompt
- 素材需求
- 镜头说明
- 注意事项

---

# 10. Pipeline状态管理

所有Pipeline统一状态：

```
created
 ↓
running
 ↓
waiting_review
 ↓
approved
 ↓
completed
```

异常：

```
failed
cancelled
```

---

# 11. Pipeline失败处理

原则：

失败不可导致全部重跑。

支持：

- 单Step重试
- Artifact复用
- 人工修正后继续

例如：

```
Script生成失败

不影响

Product Insight
Pattern Matching
```

---

# 12. Pipeline与Agent关系

Agent不是整个系统。

Agent负责单个Pipeline Step。

例如：

```
Script Agent

输入：
Product + Pattern

输出：
Script Artifact
```

```
Review Agent

输入：
Script Artifact

输出：
Review Report
```

---

# 13. Pipeline工程映射

后续代码结构：

```
pipelines/

 product_understanding/
 pattern_matching/
 creative_generation/
 script_generation/
 storyboard/
 shot_decision/
 production_package/
```

每个Pipeline目录包含：

```
manifest
schema
processor
validator
tests
```

---

# 14. Codex执行原则

Codex实现Pipeline时必须遵守：

```
先Schema
 ↓
再Processor
 ↓
再Test
 ↓
最后集成
```

禁止：

- 直接写大流程脚本
- 跳过Artifact
- AI输出直接进入下一阶段
- 修改业务模型

本文档定义短视频商业内容决策引擎的运行骨架。
