---
id: 1
title: Todo App Constitution Update
stage: constitution
date: 2026-02-08
surface: agent
model: Qwen
feature: none
branch: master
user: saifullah899
command: /sp.constitution
labels: [constitution, todo-app, hackathon]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
/sp.constitution "Project: Hackathon II - Todo App Evolution

Core principles:
- Spec-Driven Development (NON-NEGOTIABLE) - All code must be generated via Claude Code from specs, no manual coding
- Phase-Based Evolution - 5 phases in order: Console → Web → Chatbot → Local K8s → Cloud
- Monorepo Organization - Single repository with frontend/backend separation
- Clean Code Standards - Descriptive names, docstrings, proper structure
- WSL 2 for Windows - Use WSL 2 for all development commands
- Security & Secrets - Environment variables, no hardcoded credentials
- AI-First Development - OpenAI Agents SDK, MCP tools for conversational interface
- Cloud-Native Architecture - Docker, Kubernetes, event-driven with Kafka and Dapr

Key standards:
- All code changes must map back to spec/plan/tasks
- Use Claude Code Subagents for reusable intelligence
- Technology stack fixed per phase
- Better Auth with JWT for frontend/backend communication
- Neon PostgreSQL for database (Phase II+)
- OpenAI ChatKit for chatbot UI (Phase III+)

Technology Stack by Phase:
Phase I: Python 3.13+, uv, Claude Code, Spec-Kit Plus, in-memory storage
Phase II: Next.js 16+, FastAPI, SQLModel, Neon PostgreSQL, Better Auth with JWT
Phase III: OpenAI ChatKit, OpenAI Agents SDK, Official MCP SDK, stateless chat endpoint
Phase IV: Docker, Minikube, Helm charts, kubectl-ai, Kagent, Gordon (Docker AI)
Phase V: Kafka (Redpanda/Strimzi), Dapr, DigitalOcean DOKS/Azure AKS/Google GKE, event-driven architecture

Constraints:
- No manual coding allowed - must use spec-driven workflow
- All phases must be completed in order
- WSL 2 required for Windows users
- Demo video under 90 seconds for each phase submission

Success criteria:
- All phases completed with working applications
- Specs/plan/tasks traceable for every feature
- Deployed applications at each phase
- Demo videos demonstrating features"
```

## Response snapshot

I've successfully updated the project constitution based on the principles you provided for the Todo App project. Here's a summary:

## Summary

- **New Version**: 1.1.0 (incremented from initial template)
- **Bump Rationale**: Added specific project principles and governance structure for the Todo App project based on your requirements
- **Files Updated**: 
  - `.specify/memory/constitution.md` (main constitution file)
  - No other files required updates as this was an initial setup

## Constitution Content

The updated constitution now includes:
- Core principles specific to the Todo App project (Spec-Driven Development, Phase-Based Evolution, etc.)
- Technology stack definitions for each phase (Console → Web → Chatbot → Local K8s → Cloud)
- Constraints and requirements for development
- Success criteria for each phase
- Governance guidelines

## Suggested Commit Message

`docs: amend constitution to v1.1.0 (Todo App Hackathon II principles)`

The constitution now properly reflects the Hackathon II - Todo App Evolution project requirements you specified, with all placeholder tokens replaced with concrete values relevant to the project. The document maintains the required structure while incorporating the specific principles and guidelines for the project.

## Outcome

- ✅ Impact: Created new constitution file with project-specific principles
- 🧪 Tests: none
- 📁 Files: 1 file updated (.specify/memory/constitution.md)
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: The constitution now properly defines the project's development principles and constraints

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification based on constitution