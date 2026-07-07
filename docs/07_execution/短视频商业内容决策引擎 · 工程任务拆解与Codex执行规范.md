# 短视频商业内容决策引擎 · 工程任务拆解与Codex执行规范

## 1. 文档定位

本文档承接：

《短视频商业内容决策引擎 · Agent与Skill设计》

目标：

将系统设计转换为 Codex 可执行的工程任务。

本文件定义：

- 工程任务拆解方式
- Codex执行流程
- 验收标准
- 开发边界
- 版本推进方式

核心原则：

> Codex不负责创造系统，只负责实现已经确定的系统。

---

# 2. Codex工作输入链

Codex执行必须遵循：

```
Master Design
      ↓
System Architecture
      ↓
Domain Model
      ↓
Schema
      ↓
Pipeline Design
      ↓
Task Specification
      ↓
Code Implementation
```

禁止跳过中间设计层直接开发。

---

# 3. 工程任务拆解原则

## 3.1 原子化任务

每个Task必须满足：

- 单一目标
- 明确输入
- 明确输出
- 可独立测试
- 可验收

错误：

```
实现整个视频生成系统
```

正确：

```
实现 Content Pattern 数据模型
```

---

# 4. Task标准模板

每个工程任务必须包含：

```
Task ID:

Task Name:

Purpose:

Input:

Output:

Related Documents:

Files Changed:

Implementation Steps:

Acceptance Criteria:

Test Requirements:

Rollback Plan:
```

---

# 5. 开发阶段划分

## Phase 0 项目初始化

目标：

建立工程基础。

任务：

- 初始化目录结构
- 配置开发环境
- 创建基础文档
- 创建测试框架

输出：

```
可运行空项目
```

---

# Phase 1 Domain Layer

目标：

实现业务实体。

任务：

## T1 Product Model

实现：

Product对象

验收：

- 字段符合Schema
- 可序列化
- 有测试

---

## T2 Content Pattern Model

实现：

拍法知识库模型。

验收：

- 支持分类
- 支持版本
- 支持查询

---

# Phase 2 Schema Layer

目标：

建立数据契约。

任务：

- 创建JSON Schema
- 创建Validator
- 创建测试样例

验收：

```
invalid data
     ↓
reject

valid data
     ↓
pass
```

---

# Phase 3 Pipeline Engine

目标：

建立任务执行框架。

任务：

- Pipeline定义
- Step执行器
- Artifact管理
- 状态管理

验收：

可以运行：

```
Input Artifact
 ↓
Step
 ↓
Output Artifact
```

---

# Phase 4 AI Integration

目标：

接入AI能力。

任务：

- AI Gateway
- Prompt管理
- 输出校验
- 调用记录

验收：

AI输出必须：

```
LLM
 ↓
Schema Validation
 ↓
Artifact
```

---

# Phase 5 Application Layer

目标：

提供用户使用入口。

任务：

- API
- Web页面
- 用户任务管理

---

# 6. Codex执行流程

每次执行必须：

## Step 1 理解

读取：

```
Master Design
相关Architecture
相关Schema
```

---

## Step 2 计划

输出：

- 修改文件
- 修改原因
- 实现步骤

未经确认不得扩大范围。

---

## Step 3 实现

要求：

- 遵守目录规范
- 遵守Schema
- 使用已有模块

---

## Step 4 验证

必须执行：

- 单元测试
- Schema验证
- 集成检查

---

## Step 5 汇报

输出：

```
完成内容
修改文件
测试结果
遗留问题
下一步建议
```

---

# 7. 禁止行为

Codex禁止：

## 7.1 自行改变架构

例如：

未经确认新增：

- 微服务
- 数据库
- Agent
- Pipeline

---

## 7.2 业务逻辑和代码混合设计

禁止：

先写代码，再反推业务。

---

## 7.3 一次生成大系统

禁止：

```
一次任务完成全部功能
```

必须：

```
小任务
 ↓
测试
 ↓
合并
 ↓
继续
```

---

# 8. Git版本管理规范

每个Task对应一次提交。

格式：

```
feat(pattern): add content pattern model

fix(schema): validate script artifact
```

禁止：

一个commit包含多个无关功能。

---

# 9. 验收标准

功能完成必须满足：

## 业务层

- 符合设计文档
- 不改变业务模型

## 数据层

- Schema通过
- Artifact完整

## 工程层

- 测试通过
- 无明显技术债

---

# 10. 最终Codex工作模式

最终开发模式：

```
GPT
 |
 | 设计
 ↓
Master Design
 |
 | 约束
 ↓
Architecture
 |
 | 数据契约
 ↓
Schema
 |
 | 任务
 ↓
Codex
 |
 | 实现
 ↓
Code
 |
 | 验证
 ↓
Test
```

本文档是短视频商业内容决策引擎进入实际开发阶段的执行规范。
