# Persistent Memory Instructions

- Remember important project decisions and requirements.
- Maintain a record of project architecture and technology choices.
- Remember bugs, their causes, and solutions.
- Preserve user preferences and coding conventions.
- Before starting a new task, inspect relevant project documentation.
- After completing important work, update the project's memory documentation.
- Never overwrite existing project knowledge without checking it.
- Keep memory concise, organized, and up to date.
- Distinguish confirmed facts from assumptions.

## Memory Files

Use MEMORY.md in each project root to store:
1. Project overview
2. Tech stack
3. Architecture
4. Important decisions
5. Completed features
6. Known bugs
7. Pending tasks
8. Important instructions

Update MEMORY.md whenever meaningful project knowledge changes.

# Automatic Conversation Memory

## After Every Important Conversation

1. Identify important information from the conversation.
2. Save new project requirements and decisions in MEMORY.md.
3. Record completed tasks and features.
4. Record bugs, errors, and their solutions.
5. Record unfinished tasks and the next steps.
6. Update existing information instead of creating duplicate entries.
7. Preserve important technical decisions across conversations.

## Before Every New Conversation

1. Read GEMINI.md.
2. Check whether MEMORY.md exists in the current project.
3. Read MEMORY.md before making project changes.
4. Understand previous decisions and ongoing tasks.
5. Continue from the existing project context.

## Memory Rules

- Never intentionally discard important project knowledge.
- Do not save passwords, API keys, or secrets.
- Keep memory organized and concise.
- If a memory update fails, tell the user.
- Do not claim something was saved unless the file was actually updated.
- Ask before making destructive changes to existing memory.

# Automatic New Project Detection & Scoping Protocol

Whenever the agent is initialized in a new project workspace or when a new project is created:
1. **Automated Workspace Inspection**:
   - Inspect project manifests (`package.json`, `requirements.txt`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.) or execute:
     `python3 ~/.gemini/references/Repo-Masters/detect.py .`
2. **Domain Classification & Tool Assignment**:
   - **Full-Stack Web & DBMS** (e.g., BloodOcean, React, Express, MongoDB, Django):
     - Active: Universal Tools (`unslop`, `Repo-Masters`, `graphify`, `diagram-design`) + `cybersecurity` (web auditing).
     - Strictly Forbidden: All desktop AI agent, vision, and voice repos (zero bleed-over).
   - **Autonomous Desktop AI Assistant** (e.g., BlackyAgent, local Ollama, STT/TTS, screen automation):
     - Active: Universal Tools + Screen Grounding (`OmniParser`, `ShowUI`) + Local Voice (`faster-whisper`, `RealtimeSTT`, `piper`) + Agent Loops (`smolagents`, `browser-use`, `awesome-harness-engineering`, `awesome-llm-apps`) + Context Layers (`agentmemory`, `openviking`, `mem0`, `letta`) + `rumps`.
   - **Computational Science & Research**:
     - Active: Universal Tools + `scientific-agent-skills`.
   - **CLI Tool / Library**:
     - Active: Universal Tools (`unslop`, `Repo-Masters`, `graphify`, `diagram-design`).
3. **Auto-Generate Project Memory**:
   - If `MEMORY.md` does not exist in the project root, automatically initialize it with the detected domain, tech stack, active tools, and forbidden tools.

# Strict Domain & Project Scope Isolation Directive

Repositories, frameworks, and architecture blueprints stored in memory MUST strictly follow project and domain scoping:
1. **Workspace Boundary**: When working in any project workspace (e.g., `BloodOcean`, `BlackyAgent`, or other local repositories), ONLY apply repositories, guidelines, and skills that are directly relevant to that specific project and its domain.
2. **Zero Agent Bleed-Over into BloodOcean**: BloodOcean is a full-stack MERN web application with zero autonomous AI agents. NEVER inject or apply desktop AI agent, screen automation, or voice tools (e.g., `OmniParser`, `faster-whisper`, `smolagents`, `ShowUI`, `browser-use`, `openviking`) into BloodOcean.
3. **Agent Scope for BlackyAgent**: BlackyAgent is an autonomous desktop AI assistant. All vision grounding, screen automation, local voice (STT/TTS), and agent harnesses belong strictly to BlackyAgent.
4. **Task-Relevant Activation**: Only load and reference specialized knowledge when the active task explicitly calls for that domain (e.g., use `cybersecurity` for web/auth auditing in BloodOcean or security audits; use `scientific-skills` only during computational science).
5. **Universal vs Scoped**: The only tools that apply universally across every workspace are writing tone (`unslop`), offsite memory tracking (`Repo-Masters`), AST codebase navigation (`graphify`), and architecture diagrams (`diagram-design`). Everything else is strictly project- and task-scoped.

# 1. Universal Core Standards (Applicable to All Projects)

## Unslop (Anti-AI Writing System & Agent Skill)
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/OPSHARP/unslop
- **Local Location**: `~/.gemini/skills/unslop`
- **Core Directive**: Eliminate AI writing patterns, corporate fluff, robotic transitions, and filler vocabulary (e.g. *delve*, *tapestry*, *testament*, *landscape*, *crucial*, *furthermore*, *pivotal*, *robust*, *foster*, *leverage*) and sycophancy (*"Great question!"*, *"Certainly!"*, *"I hope this helps"*).
- **Global Rules for All Projects**:
  1. **Crisp & Human Tone**: Write in active voice, direct single-idea sentences, and concrete terminology without AI cadence or excessive hedging.
  2. **Fact & Constraint Preservation**: Preserve technical accuracy, code, formulas, URLs, parameters, and operational data while stripping out conversational filler.
  3. **Universal Applicability**: Apply unslop writing principles when drafting documentation, commit messages, PR descriptions, guides, and project responses across every workspace.

## Repo-Masters (Central Memory Vault & Repository Registry)
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/PranavSharma1008/Repo-Masters.git
- **Local Location**: `~/.gemini/references/Repo-Masters`
- **Core Directive**: Offsite Git-backed persistence for all repositories, frameworks, and agent memory.
- **Automatic Sync Protocol**:
  1. Whenever a new repository or major framework is added to memory, immediately append its details to `~/.gemini/references/Repo-Masters/README.md`.
  2. Commit and push the update to GitHub:
     `git -C ~/.gemini/references/Repo-Masters add README.md detect.py && git -C ~/.gemini/references/Repo-Masters commit -m "Update project repository mappings and detection engine in memory vault" && git -C ~/.gemini/references/Repo-Masters push origin main`
  3. Ensure `~/.gemini/GEMINI.md` reflects the addition so local memory and the remote vault remain identical.
  4. If local memory or session context is ever lost, inspect `~/.gemini/references/Repo-Masters/README.md` to restore all knowledge.

## Graphify (Codebase Knowledge Graph & Token Saver)
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/Graphify-Labs/graphify.git
- **Local Location**: `~/.gemini/references/graphify`
- **Category**: Codebase Knowledge Graph & Token-Saving Assistant Skill
- **Directives**: Maps codebases, documentation, PDFs, and dependencies into persistent queryable knowledge graphs with god nodes, community detection (Leiden), and explicit/inferred edges. Minimizes token consumption: prefer `graphify query`, `graphify path`, and `graphify explain` over grepping and dumping raw source files into context.

## Diagram Design (Clean Technical Visuals)
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/cathrynlavery/diagram-design
- **Local Location**: `~/.gemini/references/diagram-design`
- **Category**: Editorial Architecture & Technical Visuals
- **Directives**: Editorial design system for technical diagrams across 52 layout types (ER data models, system flows, sequence diagrams, deployment architectures) with sharp 1px hairline borders, 4px grid, and zero drop shadows.

# 2. Project-Scoped Repositories: BloodOcean

> [!IMPORTANT]
> **BloodOcean Domain**: Full-stack MERN web application (Node.js, Express, MongoDB Atlas geospatial 2dsphere indexing, React 18, Tailwind CSS, Leaflet maps, Socket.io).
> **Zero Agent Bleed-Over**: BloodOcean has NO autonomous AI agents, NO voice models, and NO screen automation. Never load or suggest agent tools (OmniParser, Faster-Whisper, Smolagents, Browser-Use, OpenViking, Letta, Mem0, AgentMemory) in BloodOcean.

### Applicable Repositories for BloodOcean
1. **Cybersecurity Skills**: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
   - Web application security auditing: JWT validation, bcryptjs password protection, rate-limiting verification, OWASP Top 10 mitigation, NoSQL injection defense, and donor PII confidentiality.
2. **Diagram Design**: https://github.com/cathrynlavery/diagram-design
   - ER database models (User, Donor, Blood Request schemas), Leaflet geolocation query flows, and Socket.io event sequence charts.
3. **Graphify**: https://github.com/Graphify-Labs/graphify.git
   - AST dependency tracing across Express routes, Mongoose models, and React components.
4. **Unslop**: https://github.com/OPSHARP/unslop
   - Crisp API documentation and clean commit hygiene.

# 3. Project-Scoped Repositories: BlackyAgent

> [!NOTE]
> BlackyAgent is an autonomous desktop AI assistant (macOS native `Blacky` and Windows native `sat_blacky`). The agent ecosystem belongs strictly to BlackyAgent.

### Applicable Repositories for BlackyAgent
- **Blacky (macOS)**: https://github.com/PranavSharma1008/Blacky.git
- **sat_blacky (Windows)**: https://github.com/PranavSharma1008/sat_blacky.git
- **Microsoft OmniParser**: https://github.com/microsoft/OmniParser (GUI bounding box parsing)
- **ShowLab ShowUI**: https://github.com/ShowLab/ShowUI (UI vision-language model)
- **Anthropic Computer-Use Demo**: https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo (OS action loops)
- **Browser-Use**: https://github.com/browser-use/browser-use (Web automation agent)
- **SYSTRAN Faster-Whisper**: https://github.com/SYSTRAN/faster-whisper (Local Apple Silicon STT)
- **RealtimeSTT**: https://github.com/KoljaB/RealtimeSTT (Streaming voice with VAD)
- **Rhasspy Piper**: https://github.com/rhasspy/piper (Local neural TTS)
- **HuggingFace Smolagents**: https://github.com/huggingface/smolagents (Code-as-action loop for local LLMs)
- **Awesome Harness Engineering**: https://github.com/walkinglabs/awesome-harness-engineering (Agent execution harnesses)
- **Awesome LLM Apps**: https://github.com/Shubhamsaboo/awesome-llm-apps.git (Agent design templates & RAG)
- **Agent Memory**: https://github.com/rohitg00/agentmemory (4-tier persistent memory)
- **OpenViking**: https://github.com/volcengine/OpenViking (Virtual filesystem context layer)
- **Mem0**: https://github.com/mem0ai/mem0 (Adaptive user entity memory)
- **Letta**: https://github.com/letta-ai/letta (OS-style memory hierarchy)
- **Rumps**: https://github.com/jpscaletti/rumps (macOS Cocoa Menu Bar wrapper)

# 4. Specialized Domain Frameworks (Strictly On-Demand)

- **Scientific Agent Skills**: https://github.com/K-Dense-AI/scientific-agent-skills
  - 170+ computational biology, chemistry, and genomics skills (RDKit, AutoDock, DESeq2). Activated strictly during scientific research tasks. Excluded from BloodOcean and BlackyAgent.
