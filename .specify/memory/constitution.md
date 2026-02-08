<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles: None (new constitution based on Hackathon II - Todo App Evolution principles)
Added sections: All sections (completely new content based on provided principles)
Removed sections: None (this is the initial version with new content)
Templates requiring updates: ✅ plan-template.md (constitution check section), ✅ spec-template.md (requirements section), ✅ tasks-template.md (task categorization section)
Follow-up TODOs: None
-->

# Todo App Constitution

## Core Principles

### Spec-Driven Development (NON-NEGOTIABLE)
All code must be generated via Claude Code from specs, no manual coding. Every feature and implementation detail must be traced back to specifications, plans, or tasks. This ensures reproducible, auditable, and maintainable code.

### Phase-Based Evolution
Development follows 5 sequential phases: Console → Web → Chatbot → Local K8s → Cloud. Each phase builds upon the previous one, ensuring progressive complexity and learning. No skipping phases is allowed to maintain proper architectural evolution.

### Monorepo Organization
Single repository with clear separation between frontend and backend components. This enables coordinated development, shared libraries, and simplified dependency management while maintaining clear architectural boundaries.

### Clean Code Standards
All code must follow clean code principles: descriptive variable and function names, comprehensive docstrings, proper code structure, and maintainable architecture. Code reviews must verify adherence to these standards.

### WSL 2 for Windows Development
All Windows developers must use WSL 2 for development commands to ensure consistent environments, tooling, and behavior across all platforms. This eliminates "works on my machine" issues.

### Security & Secrets Management
Environment variables must be used for all credentials and sensitive data. No hardcoded credentials are ever allowed in the codebase. Security scanning tools must be integrated into the CI/CD pipeline.

### AI-First Development
Leverage OpenAI Agents SDK and MCP tools for building conversational interfaces. All new features should consider AI integration possibilities from the design phase, promoting intelligent automation.

### Cloud-Native Architecture
Architecture must be designed for cloud deployment from the start: containerized with Docker, orchestrated with Kubernetes, event-driven with Kafka and Dapr. This ensures scalability and resilience.

## Technology Stack by Phase

### Phase I: Console Application
- Python 3.13+
- uv package manager
- Claude Code for generation
- Spec-Kit Plus for workflow
- In-memory storage

### Phase II: Web Application
- Next.js 16+ for frontend
- FastAPI for backend
- SQLModel for ORM
- Neon PostgreSQL for database
- Better Auth with JWT for authentication

### Phase III: Chatbot Interface
- OpenAI ChatKit for UI
- OpenAI Agents SDK for intelligence
- Official MCP SDK for tool integration
- Stateless chat endpoint design

### Phase IV: Local Kubernetes
- Docker containers
- Minikube for local K8s
- Helm charts for deployments
- kubectl-ai for enhanced k8s operations
- Kagent and Gordon for AI-assisted orchestration

### Phase V: Cloud Deployment
- Kafka (Redpanda/Strimzi) for messaging
- Dapr for distributed app runtime
- Cloud providers: DigitalOcean DOKS/Azure AKS/Google GKE
- Event-driven architecture patterns

## Constraints

### No Manual Coding Policy
All code changes must be generated through the spec-driven workflow. Manual coding is strictly prohibited to maintain consistency and traceability.

### Sequential Phase Completion
Phases must be completed in strict order: I → II → III → IV → V. Each phase must be fully functional before advancing to the next.

### WSL 2 Requirement for Windows
Windows users must develop exclusively within WSL 2 environment to ensure consistent development experience and tooling.

### Demo Requirements
Each phase must include a demo video under 90 seconds demonstrating the implemented features and functionality.

## Success Criteria

### Phase Completion
Each phase must be completed with a fully functional application that meets all specified requirements for that phase.

### Traceability
Every feature and code change must be traceable back to specific items in specs, plans, or tasks documents.

### Deployment Verification
Applications must be successfully deployed at each phase with working functionality.

### Demo Quality
Demo videos must clearly demonstrate all implemented features and meet the 90-second requirement.

## Governance

This constitution governs all development activities for the Todo App project. All pull requests and code reviews must verify compliance with these principles. Any complexity must be justified against these guidelines. Use this constitution as the primary reference for development decisions and dispute resolution.

**Version**: 1.1.0 | **Ratified**: 2026-02-08 | **Last Amended**: 2026-02-08