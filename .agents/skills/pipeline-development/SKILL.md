---
name: pipeline-development
description: Use when implementing workflow pipelines or processing chains.
---

# Pipeline Development Skill


Every pipeline step must define:

Input Artifact

↓

Process

↓

Output Artifact

↓

Validation


Requirements:

- Each step must be independently testable.
- Pipeline state must be observable.
- Failures must be recoverable.
- Do not create hidden data flow.