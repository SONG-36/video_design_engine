---
name: schema-first
description: Use when creating data models, artifacts, API contracts, or AI outputs. Requires schema before implementation.
---

# Schema First Skill

Development order:

Schema
↓
Example Data
↓
Validator
↓
Implementation
↓
Test


Rules:

- No business code before schema definition.
- All artifacts require validation.
- AI output must pass schema validation.
- Never use uncontrolled JSON structures.