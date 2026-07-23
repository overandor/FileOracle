# DeepWiki - Agent Continuity, Work & Memory Architecture

## Executive Summary
DeepWiki provides comprehensive architecture diagrams, project documentation, source linkages, and repository-wide context for autonomous AI agents. By capturing work trajectory, contextual lineage, state provenance, and persistent memory across sessions, agents maintain continuous operational context across long-running tasks.

---

## 1. Core Architecture & Concepts

### 1.1 Repository Indexing & Deep Scanning
DeepWiki builds structured representations of codebases by parsing source trees, identifying entry points, mapping dependencies, and generating cryptographic hashes (SHA-256) for every file node.

- **Nodes**: Represent directories, source files, asset artifacts, and execution modules.
- **Edges**: Represent file imports, hierarchy containment, operational call graphs, and lineage transitions.
- **Provenance Attestation**: Each node embeds cryptographic metadata (SHA-256 hashes, timestamps, issuer attestation) to guarantee tamper-proof file lineage.

### 1.2 Agent Continuity Engine
Agent continuity allows autonomous agents to resume work across sessions without context loss. It relies on three primary pillars:

1. **State Persistence (Work Lineage)**: Session trajectories are logged sequentially (`transcript.jsonl` / `transcript_full.jsonl`).
2. **Contextual Memory**: Memory stores capture environment configurations, user preferences, API key structures, and past plan approvals.
3. **Attestation & Provenance**: Execution state and code diffs are verified via Merkle trees, ensuring that any state mutation has verifiable collateralization and auditability.

---

## 2. Working with Autonomous Agents (Devin / Antigravity)

### 2.1 Prompting & Task Delegation
Effective agent interaction relies on declarative intent specification:
- Define clear constraints (e.g. tech stack, styling guidelines, error-handling contracts).
- Provide authoritative references or repository entry points.
- Use explicit verification loops (e.g. `pytest`, automated integration tests).

### 2.2 DeepWiki Integration Flow
```mermaid
graph TD
    A[User Request / Goal] --> B[DeepWiki Indexer]
    B --> C[Graph Builder & SHA-256 Hasher]
    C --> D[Merkle Provenance Tree]
    D --> E[Agent Memory & State Manager]
    E --> F[Autonomous Execution Loop]
    F --> G[Verifiable Receipt & Artifact Generation]
```

---

## 3. Multi-Platform Deployment Strategy

DeepWiki and FileOracle applications are packaged for frictionless deployment across modern cloud platforms:

| Platform | Deployment Mechanism | Configuration |
| :--- | :--- | :--- |
| **Vercel** | Serverless Python Function + Static Frontend | `vercel.json` |
| **Netlify** | Netlify Functions + Publish Dir | `netlify.toml` |
| **Hugging Face** | Docker Container Space | `Dockerfile` |
| **GitHub Actions** | Automated CI/CD Pipeline | `.github/workflows/deploy.yml` |

---

## 4. Agent Memory & Continuity Schema

To guarantee seamless handoff between task execution cycles, the agent memory structure is serialized as follows:

```json
{
  "session_id": "bc2ee1d4-c7f8-4263-8e06-1dbc0205e6b4",
  "agent_identity": "Antigravity",
  "memory_state": {
    "user_preferences": {
      "theme": "dark-glassmorphism",
      "font": "Inter",
      "backend_framework": "FastAPI"
    },
    "provenance_root": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "active_checkpoint": 1,
    "completed_tasks": [
      "Environment setup & SDK installation",
      "FileOracle FastAPI backend & D3.js frontend scaffolding",
      "Graph builder with SHA-256 provenance attestation",
      "Deployment configs for Vercel, Netlify, Docker, GitHub Actions"
    ]
  }
}
```

---

## 5. Security & Provenance Guidelines
- **Token Security**: Never commit raw tokens into source repositories.
- **Data Integrity**: Validate file provenance using SHA-256 and Merkle proofs before performing state mutations.
- **Verification First**: Always run automated tests (`pytest`) before declaring task completion.
