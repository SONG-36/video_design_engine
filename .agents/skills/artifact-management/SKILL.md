---
name: artifact-management
description: Use when creating, modifying, storing, or passing artifacts between modules.
---

# Artifact Management Skill


Every artifact requires:

- artifact_id
- artifact_type
- version
- source
- status
- metadata


Rules:

- Never overwrite historical artifacts.
- Always create versions.
- Track artifact lineage.
- Validate before passing downstream.