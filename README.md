# Repo-Masters: Agent Memory Vault & Repository Registry

Centralized offsite registry of all repositories, frameworks, and architecture standards. Repositories are strictly partitioned into **Universal Tools** (usable across every project) and **Project-Scoped Tools** (mapped strictly to the architecture of each individual project).

---

## 🔍 Automatic Project Detection Engine (For Any New Project)

When you create or open any new project, Repo-Masters automatically identifies the project's domain archetype, detects its tech stack, and activates only the relevant repositories while strictly excluding unrelated ones (preventing agent bleed-over).

### 1. Run the Detection Tool on Any Project
```bash
# Analyze any project directory and view active/excluded tools
python3 ~/.gemini/references/Repo-Masters/detect.py /path/to/new-project

# Automatically initialize or update MEMORY.md with the detected scope
python3 ~/.gemini/references/Repo-Masters/detect.py /path/to/new-project --init-memory

# Output machine-readable JSON for agents and pipelines
python3 ~/.gemini/references/Repo-Masters/detect.py /path/to/new-project --json
```

### 2. How Domain Archetypes Are Detected
| Domain Archetype | Detected Manifests & Markers | Active Repositories | Strictly Excluded Repositories | Live Example |
| :--- | :--- | :--- | :--- | :--- |
| **Full-Stack Web & DBMS** | `package.json`, React, Express, MongoDB, Tailwind, Vite, Django, FastAPI web | Universal Tools + `Cybersecurity Skills` | ❌ All desktop AI, vision, & voice agent repos | **BloodOcean** |
| **Autonomous Desktop AI Assistant** | Ollama, `SpeechRecognition`, Faster-Whisper, Piper, GUI automation, `smolagents` | Universal Tools + Screen Grounding + Audio + Agent Loops + Context Layers | ❌ None (On-demand web & scientific tools) | **BlackyAgent** |
| **Computational Science** | RDKit, BioPython, DESeq2, QIIME2, molecular modeling, BIDS | Universal Tools + `Scientific Agent Skills` | ❌ Desktop AI agent repos | Scientific research tasks |
| **CLI / Core Library** | `setup.py`, `Cargo.toml`, `go.mod`, Click, Argparse, zero agent/web markers | Universal Tools (`Unslop`, `Graphify`, `Diagram Design`, `Repo-Masters`) | ❌ All domain-specific repos | Tools & packages |

---

## Project-to-Repository Mapping Matrix

| Repository / Tool | Category / Domain | BloodOcean (MERN Web) | BlackyAgent (Desktop AI) | Auto-Detection Trigger (New Projects) | Core Function |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Unslop** | Universal Writing Standard | ✅ Active | ✅ Active | **Always Active** (All projects) | Eliminates AI writing patterns, corporate filler, and conversational fluff |
| **Repo-Masters** | Universal Vault & Registry | ✅ Active | ✅ Active | **Always Active** (All projects) | Central Git-backed persistence for repositories, rules, and recovery scripts |
| **Graphify** | Universal Code Analysis | ✅ Active | ✅ Active | **Always Active** (All projects) | AST codebase knowledge graph; queries structure to minimize context tokens |
| **Diagram Design** | Universal Architecture | ✅ Active | ✅ Active | **Always Active** (All projects) | 52 editorial layout types for ER models, flowcharts, and system designs |
| **Cybersecurity Skills** | Web Security & Auditing | ✅ Active | ⚙️ On-Demand | Detected web server, auth, JWT, or database manifests | Web security audits, JWT hardening, OWASP protection, rate-limiting checks |
| **Blacky / BlackyAgent** | Core Project (macOS) | ❌ Excluded | ✅ Core | Target workspace is BlackyAgent macOS | macOS native desktop assistant with local Ollama and push-to-talk |
| **sat_blacky** | Core Project (Windows) | ❌ Excluded | ✅ Core | Target workspace is sat_blacky Windows | Windows native assistant with MCQ solver, WhatsApp, and Ollama tool calls |
| **OmniParser** | Screen Vision Grounding | ❌ Excluded | ✅ Active | Detected desktop assistant / screen automation requirement | Screen bounding-box parser for UI icons and text coordinates |
| **ShowUI** | GUI Vision-Language Model | ❌ Excluded | ✅ Active | Detected desktop UI vision navigation requirement | Vision-language model for desktop UI grounding and click navigation |
| **Computer-Use Demo** | OS Action Execution | ❌ Excluded | ✅ Active | Detected desktop OS mouse/keyboard automation | Reference patterns for mouse/keyboard loops and execution safety gates |
| **Browser-Use** | Web Automation Agent | ❌ Excluded | ✅ Active | Detected autonomous web navigation or browser agent task | Autonomous browser agent for DOM pruning and coordinate clicking |
| **Faster-Whisper** | Local Audio / STT | ❌ Excluded | ✅ Active | Detected speech input / audio streaming requirement | Fast local Speech-to-Text on Apple Silicon M2 via CTranslate2 |
| **RealtimeSTT** | Local Audio / STT | ❌ Excluded | ✅ Active | Detected push-to-talk / live mic audio requirement | Low-latency voice streaming with Voice Activity Detection (VAD) |
| **Piper** | Local Speech / TTS | ❌ Excluded | ✅ Active | Detected spoken audio response requirement | Fast local neural speech synthesis with zero cloud latency |
| **Smolagents** | Code-as-Action Agent | ❌ Excluded | ✅ Active | Detected local LLM tool-calling loop requirement | Python execution tool loop optimized for small local LLMs (`qwen3.5:4b`) |
| **Awesome Harness Engineering** | Agent Harness Patterns | ❌ Excluded | ✅ Active | Detected autonomous agent execution or eval harness | Maker-checker validation loops, autonomy gates, and eval suites |
| **Awesome LLM Apps** | Agent Design Catalog | ❌ Excluded | ✅ Active | Detected RAG or multi-agent architecture design | 100+ production agent templates and RAG architectures |
| **Agent Memory** | Persistent Memory Layer | ❌ Excluded | ✅ Active | Detected cross-session agent memory requirement | 4-tier persistent memory consolidation (BM25, vector, graph) |
| **OpenViking** | Context Virtual FS | ❌ Excluded | ✅ Active | Detected hierarchical context filesystem requirement | Hierarchical `viking://` virtual filesystem context management |
| **Mem0** | Adaptive Memory Engine | ❌ Excluded | ✅ Active | Detected user entity and preference memory requirement | Long-term user preference and session entity extraction |
| **Letta** | Hierarchical Context | ❌ Excluded | ✅ Active | Detected OS-level RAM vs Disk context management | OS-style memory management separating working context from disk |
| **Rumps** | macOS Desktop UI | ❌ Excluded | ✅ Active | Detected macOS Cocoa Menu Bar companion requirement | Cocoa NSStatusBar wrapper for menu bar companion and status |
| **Scientific Agent Skills** | Computational Science | ❌ Excluded | ❌ Excluded | Detected RDKit, BioPython, DESeq2, or genomics | RDKit, AutoDock, DESeq2 (specialized scientific research tasks only) |

---

## 1. Universal Tools (Usable Across All Projects)

The following repositories apply to every project workspace regardless of domain, architecture, or programming language:

### Unslop
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/OPSHARP/unslop
- **Local Location**: `~/.gemini/skills/unslop`
- **Category**: Writing Standard & Agent Skill
- **Directives**:
  - Direct, active voice; single-idea sentences.
  - Zero conversational filler, sycophancy, or AI clichés (*delve*, *tapestry*, *testament*, *landscape*, *crucial*, *furthermore*, *pivotal*, *robust*, *foster*, *leverage*).
  - Exact preservation of code, parameters, URLs, and operational constraints.
  - Apply across all commit messages, PR descriptions, documentation, and agent responses.

### Repo-Masters
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/PranavSharma1008/Repo-Masters.git
- **Local Location**: `~/.gemini/references/Repo-Masters`
- **Category**: Central Memory Vault & Registry
- **Directives**:
  - Stores all registered repositories, scoping rules, and memory directives offsite on GitHub.
  - Protects agent configuration against local machine resets or session wipes.
  - Automatically syncs whenever a new repository or architectural change is recorded.

### Graphify
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/Graphify-Labs/graphify.git
- **Local Location**: `~/.gemini/references/graphify`
- **Category**: Codebase Knowledge Graph & Token Saver
- **Directives**:
  - Maps codebases, documentation, and dependencies into persistent queryable knowledge graphs using local AST analysis.
  - Minimizes token consumption: prefer `graphify query`, `graphify path`, and `graphify explain` over grepping and dumping raw source files into context.
  - Works on any codebase structure (JavaScript/Node.js, React, Python, Markdown).

### Diagram Design
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/cathrynlavery/diagram-design
- **Local Location**: `~/.gemini/references/diagram-design`
- **Category**: Editorial Architecture & Technical Visuals
- **Directives**:
  - Generates technical diagrams across 52 layout types (ER data models, system flows, sequence diagrams, deployment architectures).
  - Clean editorial design with sharp 1px hairline borders, 4px grid, and zero drop shadows.
  - Outputs HTML, SVG, and PNG artifacts.

---

## 2. Project-Scoped Repositories: BloodOcean

### Project Overview
- **Name**: BloodOcean (Blood Donation Finder)
- **Workspace**: `/Users/pranavsharma/Documents/Projects /Done/BloodOcean`
- **Domain**: Full-Stack MERN Web Application & Geospatial Database System
- **Purpose**: Connects blood donors with recipients in emergency transfusion situations using real-time geolocation matching.
- **Tech Stack**:
  - **Frontend**: React 18, Vite, Tailwind CSS, Leaflet / React-Leaflet, Framer Motion, GSAP, Lucide React, Socket.io client.
  - **Backend**: Node.js, Express.js, MongoDB Atlas (GeoJSON Point & 2dsphere indexing for `$nearSphere` radius search), Socket.io, JWT, bcryptjs, Helmet, Express-rate-limit, HPP, Nodemailer, Jest.

### Applicable Repositories & Tools for BloodOcean

#### 1. Cybersecurity Skills
- **Scope**: `BloodOcean` (Security Audits & Hardening) / `Specialized`
- **Repository**: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- **Local Location**: `~/.gemini/references/cybersecurity-skills`
- **Category**: Web Application Security & Compliance
- **Application to BloodOcean**:
  - Audit JWT authentication, session handling, and bcrypt password hashing.
  - Validate Express rate-limiting, Helmet headers, CORS policies, and HTTP parameter pollution (HPP).
  - Verify MongoDB query sanitation to prevent NoSQL injection.
  - Ensure emergency donor contact details and PII adhere to health data privacy best practices.

#### 2. Diagram Design
- **Scope**: `Global` (Applied to BloodOcean)
- **Repository**: https://github.com/cathrynlavery/diagram-design
- **Application to BloodOcean**:
  - Generate Entity-Relationship (ER) models for User, Donor, and Blood Request schemas.
  - Map geospatial query flows (`$nearSphere` radius execution) and Leaflet map rendering pipelines.
  - Document Socket.io event sequence diagrams (real-time transfusion requests, donor notifications).

#### 3. Graphify
- **Scope**: `Global` (Applied to BloodOcean)
- **Repository**: https://github.com/Graphify-Labs/graphify.git
- **Application to BloodOcean**:
  - Trace end-to-end dependencies between Express controller routes, Mongoose models, and React front-end components without token-heavy file dumps.

#### 4. Unslop
- **Scope**: `Global` (Applied to BloodOcean)
- **Repository**: https://github.com/OPSHARP/unslop
- **Application to BloodOcean**:
  - Maintain crisp, human-readable API documentation, deployment guides, and error messaging.

### Strict Negative Directive: Zero Agent Bleed-Over for BloodOcean

> [!IMPORTANT]
> **No Agent Frameworks in BloodOcean**:
> BloodOcean is a standard web application. It contains **no autonomous AI agents, no desktop automation, no computer-use loops, and no speech synthesis**.
>
> The following repositories have **zero utility in BloodOcean** and are **strictly forbidden** from being loaded, referenced, or applied during BloodOcean work:
> - **Screen / Vision Automation**: OmniParser, ShowUI, Computer-Use Demo, Browser-Use.
> - **Audio / Voice Processing**: Faster-Whisper, RealtimeSTT, Piper.
> - **Agent Harnesses & Frameworks**: Smolagents, Awesome-Harness-Engineering, Awesome-LLM-Apps, OpenViking, Mem0, Letta, Agent Memory.

---

## 3. Project-Scoped Repositories: BlackyAgent

### Project Overview
- **Name**: Blacky / BlackyAgent (macOS Native) & sat_blacky (Windows Native)
- **Workspace (macOS)**: `/Users/pranavsharma/Documents/Projects /Pending /BlackyAgent`
- **Workspace (Windows)**: `D:\sat_blacky-main\sat_blacky-main`
- **Domain**: Autonomous Desktop AI Assistant System
- **Purpose**: Local-first autonomous assistant operating via push-to-talk voice, local Ollama models, desktop screen grounding, GUI automation, and persistent memory.

### Applicable Repositories (The Agent Ecosystem)

#### Core Project Repositories
- **Blacky / BlackyAgent**: https://github.com/PranavSharma1008/Blacky.git
  - macOS native desktop assistant with Fn/Option push-to-talk voice, local Ollama function calling, deterministic fast-path routing, and compact floating companion window.
- **sat_blacky**: https://github.com/PranavSharma1008/sat_blacky.git
  - Windows native assistant with Alt push-to-talk voice, VRAM-aware Ollama function calling (`qwen2.5:3b`/`qwen3.5:4b`), Screen Companion mode, autonomous MCQ solver, and WhatsApp automation.

#### Screen Grounding, Vision & GUI Automation
- **Microsoft OmniParser**: https://github.com/microsoft/OmniParser
  - Parses desktop/UI screenshots into structured bounding boxes with semantic icon and text labels. Eliminates manual coordinate guessing.
- **ShowLab ShowUI**: https://github.com/ShowLab/ShowUI
  - Vision-language model trained for desktop UI grounding and click navigation.
- **Anthropic Computer-Use Demo**: https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo
  - Reference implementation for coordinate clicking, keyboard typing, screenshot capture loops, click recovery, and safety gating.
- **Browser-Use**: https://github.com/browser-use/browser-use
  - Autonomous web browser agent for DOM pruning, coordinate clicking, and multi-step web task execution.

#### Local Speech & Audio Processing (Zero Cloud Latency)
- **SYSTRAN Faster-Whisper**: https://github.com/SYSTRAN/faster-whisper
  - 100% local, low-latency Speech-to-Text on Apple Silicon M2 via CTranslate2.
- **RealtimeSTT**: https://github.com/KoljaB/RealtimeSTT
  - Zero-delay push-to-talk audio streaming with automatic Voice Activity Detection (VAD).
- **Rhasspy Piper**: https://github.com/rhasspy/piper
  - High-performance local neural speech synthesis running in real time on CPU/GPU.

#### Agent Runtime, Tool Execution & Orchestration
- **HuggingFace Smolagents**: https://github.com/huggingface/smolagents
  - Minimalist Python code-as-action agent framework. Prevents small local models (`qwen3.5:4b`) from hallucinating JSON schemas.
- **Awesome Harness Engineering**: https://github.com/walkinglabs/awesome-harness-engineering
  - Architectural blueprints for agent harnesses: maker-checker validation loops, planning-execution isolation, and autonomy boundaries.
- **Awesome LLM Apps**: https://github.com/Shubhamsaboo/awesome-llm-apps.git
  - 100+ production agent templates and RAG architectures for benchmarking and reference.

#### Agent Memory & Context Storage
- **Agent Memory**: https://github.com/rohitg00/agentmemory
  - 4-tier persistent memory consolidation (working, episodic, semantic, procedural) using hybrid BM25, dense vector search, and knowledge graph traversal.
- **OpenViking**: https://github.com/volcengine/OpenViking
  - Context layer organizing memory, sessions, and skills hierarchically under a unified virtual filesystem (`viking://`).
- **Mem0**: https://github.com/mem0ai/mem0
  - Adaptive long-term memory engine extracting user preferences, session outcomes, and entities.
- **Letta**: https://github.com/letta-ai/letta
  - OS-style memory hierarchy partitioning working context (RAM) from archival storage (Disk).

#### Desktop UI Integration
- **Rumps**: https://github.com/jpscaletti/rumps
  - macOS Cocoa NSStatusBar Python wrapper for Menu Bar status icons, companion actions, and background daemon controls.

---

## 3b. BlackyAgent — Mandatory Development Rules

1. **Inspect before modifying** — Read the actual existing source code before making any change.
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

## 3c. Project-Scoped Repositories: fixKaro

### Project Overview
- **Name**: fixKaro
- **Workspace**: `/Users/pranavsharma/Documents/Projects /Pending /fixKaro`
- **Domain**: Universal AI-Powered Writing & Prompt Optimization Platform across Desktop Applications
- **Architecture**:
  1. **Web Dashboard (`web/`)**: React 18, TypeScript, Vite, Tailwind CSS, Lucide icons (hosted on Vercel).
  2. **Native macOS Companion (`desktop/src-tauri/`)**: Tauri 2, Rust, macOS Accessibility (`ApplicationServices`), CoreGraphics event taps, Menu Bar tray, Loopback HTTP bridge on `127.0.0.1:24108`.
  3. **Local AI Engine**: Ollama (`qwen3.5:4b`), local inference with `"think": false` and `"keep_alive": "2h"` for sub-2s latency.
- **Active Tools**: Universal Tools (`Unslop`, `Repo-Masters`, `Graphify`, `Diagram Design`) + `Cybersecurity Skills` (bridge origin security and parameter injection defense).
- **Zero Bleed-Over**: Excludes autonomous desktop GUI vision agents (OmniParser, ShowUI) and speech models (Faster-Whisper, Piper). Text replacement is focused strictly on user-highlighted text via AXUIElement or synthetic keyboard event taps.

---

## 4. Specialized Domain Frameworks (Strictly On-Demand)

The following repositories are reserved for dedicated specialized domains and are loaded strictly when the active task requires them:

### Scientific Agent Skills
- **Scope**: `Specialized Domain` (Computational Research)
- **Repository**: https://github.com/K-Dense-AI/scientific-agent-skills
- **Local Location**: `~/.gemini/references/scientific-agent-skills`
- **Category**: AI Scientist & Computational Research Toolset
- **Directives**:
  - 170+ validated computational biology, chemistry, genomics, and clinical modeling skills (RDKit, AutoDock, DESeq2, QIIME2, BIDS, Arbor).
  - Activated only during bioinformatics, molecular modeling, or clinical research workflows.
  - Excluded from both standard web development (BloodOcean) and desktop agent tasks (BlackyAgent).

---

## 5. Automated Sync Protocol

Whenever a new repository or architectural change is recorded:
1. Append the repository entry with its explicit `Scope` (`Universal`, `BloodOcean`, `BlackyAgent`, or `Specialized`) to this file (`README.md`).
2. Commit and push the changes to GitHub:
   ```bash
   git -C ~/.gemini/references/Repo-Masters add README.md detect.py
   git -C ~/.gemini/references/Repo-Masters commit -m "Update project repository mappings and detection engine in memory vault"
   git -C ~/.gemini/references/Repo-Masters push origin main
   ```
3. Update `~/.gemini/GEMINI.md` and `~/.gemini/references/Repo-Masters/GEMINI.md` to keep local memory and the remote vault synchronized.

---

## 6. Disaster Recovery & Machine Setup Protocol

To restore full agent memory, rules, skills, and registered reference repositories on any machine (macOS, Linux, or Windows):

### 1-Line Setup

**macOS / Linux:**
```bash
mkdir -p ~/.gemini/references && git clone https://github.com/PranavSharma1008/Repo-Masters.git ~/.gemini/references/Repo-Masters && bash ~/.gemini/references/Repo-Masters/restore.sh
```

**Windows (PowerShell):**
```powershell
mkdir -Force "$HOME\.gemini\references"; git clone https://github.com/PranavSharma1008/Repo-Masters.git "$HOME\.gemini\references\Repo-Masters"; python "$HOME\.gemini\references\Repo-Masters\restore.py"
```

### What This Automates:
1. Re-creates `~/.gemini/` directory structure (`references/`, `skills/`, `config/skills/`).
2. Restores `GEMINI.md` memory directives into `~/.gemini/GEMINI.md`.
3. Clones and updates registered reference repositories.
4. Installs and registers all skills into `~/.gemini/skills/` and `~/.gemini/config/skills/`.
5. Installs the `graphify` CLI and registers its hooks.
6. Restores full memory, detection scripts, and operational standards in seconds.
