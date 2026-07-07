---
name: architecture-review
description: Use when modifying system architecture, adding modules, changing pipelines, or making structural decisions. Ensures changes follow Master Design.
---

# Architecture Review Skill

Before implementation:

1. Read Master Design documents.
2. Check whether change affects:
   - Domain Model
   - Schema
   - Pipeline
   - Artifact flow

Rules:

- Do not introduce new modules without justification.
- Do not change business boundaries.
- Do not create duplicate functionality.
- Require architecture consistency before coding.