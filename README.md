# Repo-Masters: Agent Memory Vault & Repository Registry

Centralized offsite registry of all repositories, frameworks, and architecture standards stored across agent sessions. Repositories are strictly partitioned into **Global** (universal standards) and **Project-Scoped** (isolated to specific projects) to prevent context pollution and memory leaks across unrelated codebases.

---

## 1. Global Core Standards (Universal across all projects)

### Unslop
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/OPSHARP/unslop
- **Local Location**: `~/.gemini/skills/unslop`
- **Category**: Writing Standard & Agent Skill
- **Directives**:
  - Direct, active voice; single-idea sentences.
  - Zero conversational filler, sycophancy, or AI clichés (*delve*, *tapestry*, *testament*, *landscape*, *crucial*, *furthermore*, *pivotal*, *robust*, *foster*, *leverage*).
  - Exact preservation of code, parameters, URLs, and operational constraints.

### Repo-Masters
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/PranavSharma1008/Repo-Masters.git
- **Local Location**: `~/.gemini/references/Repo-Masters`
- **Category**: Central Memory Vault & Registry
- **Directives**:
  - Stores all registered repositories and core instructions offsite on GitHub.
  - Keeps agent memory resilient against local data loss or session resets.
  - Automatically commits and pushes new entries whenever added.

---

## 2. On-Demand Project Frameworks (Activate Strictly When Project Requires)

> [!IMPORTANT]
> **Dynamic Project-Need Directive**:
> All tools, agent skills, and reference repositories in this section are used **strictly according to project requirements**.
> - **If a project or active task requires it**, load and apply the corresponding framework.
> - **If a project does not require it**, do NOT inject, load, or bleed these tools into unrelated project workspaces.

### 1. Awesome LLM Apps
- **Role**: 100+ open-source AI agent templates, agent skills, and RAG architectures across models (Claude, Gemini, GPT, DeepSeek, Qwen).
- **Repository**: https://github.com/Shubhamsaboo/awesome-llm-apps.git
- **Local Location**: `~/.gemini/references/awesome-llm-apps`
- **Category**: Reference Catalog & Architecture Templates
- **Usage Trigger**: Use when designing, benchmarking, or implementing specialized AI agents, multi-agent workflows, or production RAG pipelines.

### 2. Browser Use — A Real Browser for Your Agent
- **Role**: Your agent opens an actual browser and runs the workflow like a person, clicking, typing, filling forms, and reaching tools that don't ship an API.
- **Repository**: https://github.com/browser-use/browser-use
- **Local Location**: `~/.gemini/references/browser-use`
- **Category**: Web Automation Framework
- **Usage Trigger**: Activate when a project or task explicitly requires autonomous web browsing, form filling, multi-tab navigation, or UI-driven web automation.

### 3. Agent Memory — Memory that Carries Across Tasks
- **Role**: Gives your agent persistent memory, so it learns across sessions instead of starting from zero every time.
- **Repository**: https://github.com/rohitg00/agentmemory
- **Local Location**: `~/.gemini/references/agentmemory`
- **Category**: Persistent Memory Layer & MCP Engine
- **Directives**: 4-tier persistent memory consolidation (working, episodic, semantic, procedural) using hybrid BM25, dense vector search, and knowledge graph traversal.
- **Usage Trigger**: Activate when a project requires long-term memory across sessions, user preference tracking, lesson capture, or decision journaling. Available skills: `remember`, `recall`, `lesson`, `forget`, `handoff`, `recap`, `memory-discipline`.

### 4. Scientific Agent Skills — Turn an Agent into a Research Assistant
- **Role**: A library of validated science skills plus scientific databases across biology, chemistry, and medicine, turning a general agent into a genuine research assistant.
- **Repository**: https://github.com/K-Dense-AI/scientific-agent-skills
- **Local Location**: `~/.gemini/references/scientific-agent-skills`
- **Category**: AI Scientist & Computational Research Toolset
- **Directives**: 170+ validated computational biology, chemistry, genomics, and clinical modeling skills (RDKit, AutoDock, DESeq2, QIIME2, BIDS, Arbor).
- **Usage Trigger**: Activate only when working on computational biology, chemistry, genomics, clinical modeling, or scientific laboratory workflows. Available skill: `scientific-skills`.

### 5. Diagram Design — Clean Diagrams for Your Agent
- **Role**: Editorial diagram types built for coding agents, sharp architecture and flow diagrams instead of the default messy ones.
- **Repository**: https://github.com/cathrynlavery/diagram-design
- **Local Location**: `~/.gemini/references/diagram-design`
- **Category**: Editorial Architecture & Technical Visuals
- **Directives**: Editorial design system for technical diagrams across 52 layout types with sharp 1px hairline borders, 4px grid, and zero drop shadows.
- **Usage Trigger**: Activate when a project requires generating architecture blueprints, delta designs, sequence diagrams, ER models, or process flows as clean HTML/SVG/PNG visual artifacts. Available skill: `diagram-design`.

### 6. Cybersecurity Skills — Security Workflows for Agents
- **Role**: A library of structured cybersecurity skills mapped to real frameworks, so your agent can run genuine security workflows.
- **Name Note**: Despite being called "Anthropic Cybersecurity Skills," this is an independent, community-created project, not an official Anthropic release. It's genuinely useful, just not made by Anthropic.
- **Repository**: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- **Local Location**: `~/.gemini/references/cybersecurity-skills`
- **Category**: MITRE & NIST Mapped Security Knowledge
- **Directives**: 818+ cybersecurity skills mapped to MITRE ATT&CK, NIST CSF 2.0, D3FEND, and MITRE ATLAS.
- **Usage Trigger**: Activate only when conducting security audits, threat modeling, vulnerability assessments, red-team analysis, digital forensics, or compliance checks. Available skill: `cybersecurity`.

### 7. Awesome Harness Engineering — Orchestration Patterns
- **Role**: A curated collection of tools, patterns, and guides for "harness engineering," the state, context delivery, and feedback loops that make an agent reliable at scale. It's the reference for structuring agents properly.
- **Repository**: https://github.com/walkinglabs/awesome-harness-engineering
- **Local Location**: `~/.gemini/references/awesome-harness-engineering`
- **Category**: Agent Runtime Architecture
- **Directives**: Architectural blueprints for autonomous agents: maker-checker validation loops, planning-execution isolation, tool permission gates, and eval suites.
- **Usage Trigger**: Activate when architecting agent execution loops, multi-agent evaluation suites, or autonomy boundaries. Available skill: `harness-engineering`.

### 8. OpenViking — The Context Layer
- **Role**: Keeps your agent from losing track of what it's doing, a context layer that unifies memory, retrieval, and state so the agent stays grounded across a long task.
- **Repository**: https://github.com/volcengine/OpenViking
- **Local Location**: `~/.gemini/references/openviking`
- **Category**: Context Database & Virtual Filesystem
- **Directives**: Unified virtual filesystem context paradigm (`viking://`) organizing agent memory, sessions, and skills hierarchically.
- **Usage Trigger**: Activate when projects require hierarchical context databases, multi-task kanban loops, or unified resource browsing across long tasks. Available skills: `openviking-memory`, `openviking-skills`, `ov-experience-memory`, `ov-kanban`, `ov-resources`.

### 9. Graphify — Codebase Knowledge Graph & Token Saver
- **Role**: Turn codebases into queryable knowledge graphs to minimize context token usage. Prefer `graphify query`, `graphify path`, `graphify explain` over grepping and dumping raw source files into context.
- **Repository**: https://github.com/Graphify-Labs/graphify.git
- **Local Location**: `~/.gemini/references/graphify`
- **Category**: Codebase Knowledge Graph & Token-Saving Assistant Skill
- **Directives**: Maps codebases, documentation, PDFs, images, and audio into persistent queryable knowledge graphs with god nodes, community detection (Leiden), and explicit/inferred edges. Automatically updates via local AST (`graphify update .`).
- **Usage Trigger**: Activate when exploring, querying, or analyzing codebases and architecture across projects. Available skill: `graphify`.

---

## 3. Project-Scoped Repositories: BlackyAgent

> [!NOTE]
> The following repositories are scoped strictly to **BlackyAgent** (`/Users/pranavsharma/Documents/Projects /Pending /BlackyAgent`). They are ignored when working on unrelated workspaces (e.g. Blood Ocean, web apps, or backend services).

### Blacky / BlackyAgent (Core Project)
- **Scope**: `BlackyAgent`
- **Repository**: https://github.com/PranavSharma1008/Blacky.git
- **Local Location**: `/Users/pranavsharma/Documents/Projects /Pending /BlackyAgent`
- **Category**: Desktop Assistant (macOS Native)
- **Directives**: Dedicated strictly to macOS. Option/Fn push-to-talk voice, local Ollama function calling, deterministic fast-path routing, and compact floating companion window.

### sat_blacky (Windows Native BlackyAgent)
- **Scope**: `BlackyAgent`
- **Repository**: https://github.com/PranavSharma1008/sat_blacky.git
- **Local Location**: `D:\sat_blacky-main\sat_blacky-main`
- **Category**: Desktop Assistant (Windows Native)
- **Directives**: Windows native autonomous desktop assistant with Alt push-to-talk voice, local Ollama function calling (VRAM-aware `qwen2.5:3b`/`qwen3.5:4b`), Screen Companion mode, autonomous MCQ solver (full completion mode), and WhatsApp automation.

### Browser-Use
- **Scope**: `BlackyAgent` (Web Automation Subsystem)
- **Repository**: https://github.com/browser-use/browser-use
- **Local Location**: `~/.gemini/references/browser-use`
- **Category**: Web Automation Framework
- **Directives**: Primary benchmark for autonomous web interactions, DOM pruning, coordinate clicking, and visual element grounding.

### Microsoft OmniParser
- **Scope**: `BlackyAgent` (Screen Grounding & Vision Automation)
- **Repository**: https://github.com/microsoft/OmniParser
- **Category**: GUI Screen Parser & Grounding Engine
- **Directives**: Parses desktop/UI screenshots into structured bounding boxes with semantic icon and text labels. Eliminates manual OCR coordinate guessing for WhatsApp and web desktop automation.

### ShowLab ShowUI
- **Scope**: `BlackyAgent` (Screen Grounding & Vision Automation)
- **Repository**: https://github.com/ShowLab/ShowUI
- **Category**: Desktop GUI Vision-Language Model
- **Directives**: Vision-language architecture trained specifically for desktop UI grounding and click navigation, optimized for desktop layouts.

### Faster-Whisper
- **Scope**: `BlackyAgent` (Local Voice - Speech-to-Text)
- **Repository**: https://github.com/SYSTRAN/faster-whisper
- **Category**: Fast Local STT (CTranslate2)
- **Directives**: 100% local, low-latency Speech-to-Text on Apple Silicon M2. Replaces cloud speech APIs and handles Indian English accents accurately.

### RealtimeSTT
- **Scope**: `BlackyAgent` (Local Voice - Speech-to-Text)
- **Repository**: https://github.com/KoljaB/RealtimeSTT
- **Category**: Real-time STT with Voice Activity Detection (VAD)
- **Directives**: Zero-delay push-to-talk audio streaming for Fn/Option walkie-talkie mode with automatic voice activity boundary detection.

### Piper
- **Scope**: `BlackyAgent` (Local Voice - Text-to-Speech)
- **Repository**: https://github.com/rhasspy/piper
- **Category**: Fast Local Neural TTS Engine
- **Directives**: High-performance local neural speech synthesis with natural voices running in real time on Mac CPU/GPU with near-zero latency.

### Smolagents
- **Scope**: `BlackyAgent` (Agent Runtime & Tool Execution)
- **Repository**: https://github.com/huggingface/smolagents
- **Category**: Minimalist Code-as-Action Agent Framework
- **Directives**: Replaces heavy JSON tool schemas with direct Python tool execution loops, preventing small local models (`qwen3.5:4b`) from hallucinating or choking on context windows.

### Anthropic Computer-Use Demo
- **Scope**: `BlackyAgent` (Desktop Action Loops)
- **Repository**: https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo
- **Category**: OS Action Loop & Safety Reference
- **Directives**: Reference patterns for coordinate clicking, keyboard typing, screenshot capture loops, click recovery, and safety gating.

### Rumps
- **Scope**: `BlackyAgent` (macOS Native Controls)
- **Repository**: https://github.com/jpscaletti/rumps
- **Category**: macOS Status Bar Python Wrapper (Cocoa NSStatusBar)
- **Directives**: Clean Python patterns for macOS Menu Bar status icons, menu actions, floating companions, and background daemons.

### Mem0
- **Scope**: `BlackyAgent` (Persistent Memory Layer)
- **Repository**: https://github.com/mem0ai/mem0
- **Category**: Adaptive Long-Term Memory Engine
- **Directives**: Memory layer extracting user preferences, past session outcomes, and facts across days with local SQLite/embeddings.

### Letta
- **Scope**: `BlackyAgent` (Hierarchical Memory Architecture)
- **Repository**: https://github.com/letta-ai/letta
- **Category**: OS-Style Memory & Context Management
- **Directives**: Hierarchical memory management partitioning working context (RAM) from archival storage (Disk) to prevent small context overflow.

---

## 3b. BlackyAgent — Mandatory Development Rules

> [!IMPORTANT]
> These rules apply to **every development task on BlackyAgent** in every session, without exception.

1. **Inspect before modifying** — Always read the actual existing source code before making any change.
2. **Reuse, never duplicate** — Use existing modules and functions. Never create parallel implementations of the same logic.
3. **Preserve working functionality** — Do not remove or disable anything currently working.
4. **No full rewrites** — Never replace the entire project or a module with a simplified stub or skeleton.
5. **Local AI only** — All AI processing runs through Ollama. Never add cloud API calls or fallbacks.
6. **Preserve all execution modes** — Changes must remain compatible with all existing launcher modes (`1.txt`–`4.txt`).
7. **Incremental changes** — Make changes in small, testable stages; never batch unrelated modifications.
8. **Test after each stage** — Run the relevant existing tests after every change before moving to the next.
9. **Regression tests required** — Add a regression test for every new feature or bug fix.
10. **No premature completion claims** — Do not report a feature as done unless it is implemented, tested, and verified.
11. **Document every file touched** — Add or update docstrings/comments in every modified or newly created file.
12. **Explain conflicts first** — If a requirement conflicts with the existing architecture, state the conflict explicitly before making any destructive change.
13. **No fake responses** — Never use hardcoded success responses, mock statistics, or simulated memory data.
14. **Git checkpoint before major changes** — Create a working backup or Git commit before any substantial modification.

---

## 4. Project-Scoped Repositories: BloodOcean

> [!IMPORTANT]
> **Strict Domain Isolation**: When active in **BloodOcean** (or any non-agent / database / web app project), all BlackyAgent, GUI automation, voice, and agent action loop repositories are **strictly deactivated and forbidden**. Only repositories relevant to BloodOcean's domain (e.g. DBMS, database schemas, web endpoints) are to be used.

*(No external repositories registered for BloodOcean yet. Repositories added for BloodOcean will be tagged with `Scope: BloodOcean`).*

---

## 5. Automated Sync Protocol

Whenever a new repository is added to memory:
1. Append the repository entry with its explicit `Scope` (`Global` or specific project name) to this file (`README.md`).
2. Commit and push the changes:
   ```bash
   git -C ~/.gemini/references/Repo-Masters add README.md
   git -C ~/.gemini/references/Repo-Masters commit -m "Add <repo-name> (Scope: <scope>) to memory vault"
   git -C ~/.gemini/references/Repo-Masters push origin main
   ```
3. Update the relevant project's `GEMINI.md` or `MEMORY.md` if scoped, or `~/.gemini/GEMINI.md` if global.

---

## 6. Disaster Recovery & New Laptop Setup Protocol

If agent memory or session state is reset, or when setting up on a new laptop (macOS, Windows, or Linux):

### 1-Line Setup on New Machine
Clone this repository and run the automated restore script:

**macOS / Linux:**
```bash
mkdir -p ~/.gemini/references && git clone https://github.com/PranavSharma1008/Repo-Masters.git ~/.gemini/references/Repo-Masters && bash ~/.gemini/references/Repo-Masters/restore.sh
```

**Windows (PowerShell / CMD):**
```powershell
mkdir -Force "$HOME\.gemini\references"; git clone https://github.com/PranavSharma1008/Repo-Masters.git "$HOME\.gemini\references\Repo-Masters"; python "$HOME\.gemini\references\Repo-Masters\restore.py"
```

### What This Automates:
1. Re-creates `~/.gemini/` directory structure (`references/`, `skills/`, `config/skills/`).
2. Copies `GEMINI.md` memory directives into `~/.gemini/GEMINI.md`.
3. Clones and updates all registered reference repositories (`awesome-llm-apps`, `browser-use`, `agentmemory`, `scientific-agent-skills`, `diagram-design`, `cybersecurity-skills`, `awesome-harness-engineering`, `openviking`, `graphify`, `unslop`).
4. Installs and registers all skills into `~/.gemini/skills/` and `~/.gemini/config/skills/`.
5. Installs the `graphify` CLI and registers its hooks.
6. Restores full memory and operational standards in seconds without manually re-adding anything.
