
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

# Strict Domain & Project Scope Isolation Directive

Repositories, frameworks, and architecture blueprints stored in memory MUST strictly follow domain and workspace scoping:
1. **Workspace Boundary**: When working in any project workspace (e.g., `BloodOcean`, `BlackyAgent`, or other local repositories), ONLY apply repositories, guidelines, and skills that are directly relevant to that specific project and its domain.
2. **Zero Bleed-Over**: NEVER inject or apply desktop AI agent, screen automation, or voice tools (e.g., `OmniParser`, `faster-whisper`, `smolagents`, `ShowUI`) into unrelated projects such as `BloodOcean` (DBMS / web systems).
3. **Task-Relevant Activation**: Only load and reference specialized knowledge when the user's active task explicitly calls for that domain (e.g., use `cybersecurity` only during security auditing; use `scientific-skills` only during computational science; use `browser-use` only during dedicated web agent automation; use `awesome-llm-apps` for agent design templates).
4. **Universal vs Scoped**: The only rules that apply universally across every workspace are writing tone (`unslop`), offsite memory tracking (`Repo-Masters`), and project memory files (`MEMORY.md`). Everything else is strictly project- and task-scoped.

# Permanent Global Core Standards

## Unslop (Anti-AI Writing System & Agent Skill)
- **Scope**: `Global` (All projects)
- **Repository**: https://github.com/OPSHARP/unslop
- **Local Location**: `~/.gemini/skills/unslop`
- **Core Directive**: Eliminate AI writing patterns, corporate fluff, robotic transitions, and filler vocabulary (e.g. *delve*, *tapestry*, *testament*, *landscape*, *crucial*, *furthermore*, *pivotal*, *robust*, *foster*, *leverage*) and sycophancy (*"Great question!"*, *"Certainly!"*, *"I hope this helps"*).
- **Global Rules for All Projects**:
  1. **Crisp & Human Tone**: Write in active voice, direct single-idea sentences, and concrete terminology without AI cadence or excessive hedging.
  2. **Fact & Constraint Preservation**: Preserve technical accuracy, code, formulas, URLs, parameters, and operational data while stripping out conversational filler.
  3. **Universal Applicability**: Apply unslop writing principles when drafting documentation, commit messages, PR descriptions, guides, and project responses across every workspace. Reference the rules, presets (`crisp`, `warm`, `expert`, `story`), and contracts from `https://github.com/OPSHARP/unslop`.

## Repo-Masters (Central Memory Vault & Repository Registry)
- **Repository**: https://github.com/PranavSharma1008/Repo-Masters.git
- **Local Location**: `~/.gemini/references/Repo-Masters`
- **Core Directive**: Offsite Git-backed persistence for all repositories, frameworks, and agent memory.
- **Automatic Sync Protocol**:
  1. Whenever a new repository or major framework is added to memory, immediately append its details to `~/.gemini/references/Repo-Masters/README.md`.
  2. Commit and push the update to GitHub:
     `git -C ~/.gemini/references/Repo-Masters add README.md && git -C ~/.gemini/references/Repo-Masters commit -m "Add <repo> to memory vault" && git -C ~/.gemini/references/Repo-Masters push origin main`
  3. Ensure `~/.gemini/GEMINI.md` reflects the addition so local memory and the remote vault remain identical.
  4. If local memory or session context is ever lost, inspect `~/.gemini/references/Repo-Masters/README.md` to restore all knowledge.

# On-Demand Project Frameworks (Activate Strictly When Project Requires)

> [!IMPORTANT]
> **Dynamic Project-Need Directive**:
> All tools, agent skills, and reference repositories in this section are used **strictly according to project requirements**.
> - **If a project or active task requires it**, load and apply the corresponding framework.
> - **If a project does not require it**, do NOT inject, load, or bleed these tools into unrelated project workspaces.

## 1. Awesome LLM Apps
- **Role**: 100+ open-source AI agent templates, agent skills, and RAG architectures across models (Claude, Gemini, GPT, DeepSeek, Qwen).
- **Repository**: https://github.com/Shubhamsaboo/awesome-llm-apps.git
- **Local Location**: `~/.gemini/references/awesome-llm-apps`
- **Category**: Reference Catalog & Architecture Templates
- **Usage Trigger**: Use when designing, benchmarking, or implementing specialized AI agents, multi-agent workflows, or production RAG pipelines.

## 2. Browser Use — A Real Browser for Your Agent
- **Role**: Your agent opens an actual browser and runs the workflow like a person, clicking, typing, filling forms, and reaching tools that don't ship an API.
- **Repository**: https://github.com/browser-use/browser-use
- **Local Location**: `~/.gemini/references/browser-use`
- **Category**: Web Automation Framework
- **Usage Trigger**: Activate when a project or task explicitly requires autonomous web browsing, form filling, multi-tab navigation, or UI-driven web automation.

## 3. Agent Memory — Memory that Carries Across Tasks
- **Role**: Gives your agent persistent memory, so it learns across sessions instead of starting from zero every time.
- **Repository**: https://github.com/rohitg00/agentmemory
- **Local Location**: `~/.gemini/references/agentmemory`
- **Category**: Persistent Memory Layer & MCP Engine
- **Directives**: 4-tier persistent memory consolidation (working, episodic, semantic, procedural) using hybrid BM25, dense vector search, and knowledge graph traversal.
- **Usage Trigger**: Activate when a project requires long-term memory across sessions, user preference tracking, lesson capture, or decision journaling. Available skills: `remember`, `recall`, `lesson`, `forget`, `handoff`, `recap`, `memory-discipline`.

## 4. Scientific Agent Skills — Turn an Agent into a Research Assistant
- **Role**: A library of validated science skills plus scientific databases across biology, chemistry, and medicine, turning a general agent into a genuine research assistant.
- **Repository**: https://github.com/K-Dense-AI/scientific-agent-skills
- **Local Location**: `~/.gemini/references/scientific-agent-skills`
- **Category**: AI Scientist & Computational Research Toolset
- **Directives**: 170+ validated computational biology, chemistry, genomics, and clinical modeling skills (RDKit, AutoDock, DESeq2, QIIME2, BIDS, Arbor).
- **Usage Trigger**: Activate only when working on computational biology, chemistry, genomics, clinical modeling, or scientific laboratory workflows. Available skill: `scientific-skills`.

## 5. Diagram Design — Clean Diagrams for Your Agent
- **Role**: Editorial diagram types built for coding agents, sharp architecture and flow diagrams instead of the default messy ones.
- **Repository**: https://github.com/cathrynlavery/diagram-design
- **Local Location**: `~/.gemini/references/diagram-design`
- **Category**: Editorial Architecture & Technical Visuals
- **Directives**: Editorial design system for technical diagrams across 52 layout types with sharp 1px hairline borders, 4px grid, and zero drop shadows.
- **Usage Trigger**: Activate when a project requires generating architecture blueprints, delta designs, sequence diagrams, ER models, or process flows as clean HTML/SVG/PNG visual artifacts. Available skill: `diagram-design`.

## 6. Cybersecurity Skills — Security Workflows for Agents
- **Role**: A library of structured cybersecurity skills mapped to real frameworks, so your agent can run genuine security workflows.
- **Name Note**: Despite being called "Anthropic Cybersecurity Skills," this is an independent, community-created project, not an official Anthropic release. It's genuinely useful, just not made by Anthropic.
- **Repository**: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- **Local Location**: `~/.gemini/references/cybersecurity-skills`
- **Category**: MITRE & NIST Mapped Security Knowledge
- **Directives**: 818+ cybersecurity skills mapped to MITRE ATT&CK, NIST CSF 2.0, D3FEND, and MITRE ATLAS.
- **Usage Trigger**: Activate only when conducting security audits, threat modeling, vulnerability assessments, red-team analysis, digital forensics, or compliance checks. Available skill: `cybersecurity`.

## 7. Awesome Harness Engineering — Orchestration Patterns
- **Role**: A curated collection of tools, patterns, and guides for "harness engineering," the state, context delivery, and feedback loops that make an agent reliable at scale. It's the reference for structuring agents properly.
- **Repository**: https://github.com/walkinglabs/awesome-harness-engineering
- **Local Location**: `~/.gemini/references/awesome-harness-engineering`
- **Category**: Agent Runtime Architecture
- **Directives**: Architectural blueprints for autonomous agents: maker-checker validation loops, planning-execution isolation, tool permission gates, and eval suites.
- **Usage Trigger**: Activate when architecting agent execution loops, multi-agent evaluation suites, or autonomy boundaries. Available skill: `harness-engineering`.

## 8. OpenViking — The Context Layer
- **Role**: Keeps your agent from losing track of what it's doing, a context layer that unifies memory, retrieval, and state so the agent stays grounded across a long task.
- **Repository**: https://github.com/volcengine/OpenViking
- **Local Location**: `~/.gemini/references/openviking`
- **Category**: Context Database & Virtual Filesystem
- **Directives**: Unified virtual filesystem context paradigm (`viking://`) organizing agent memory, sessions, and skills hierarchically.
- **Usage Trigger**: Activate when projects require hierarchical context databases, multi-task kanban loops, or unified resource browsing across long tasks. Available skills: `openviking-memory`, `openviking-skills`, `ov-experience-memory`, `ov-kanban`, `ov-resources`.

## 9. Graphify — Codebase Knowledge Graph & Token Saver
- **Role**: Turn codebases into queryable knowledge graphs to minimize context token usage. Prefer `graphify query`, `graphify path`, `graphify explain` over grepping and dumping raw source files into context. Keep graphs updated via `graphify update .`.
- **Repository**: https://github.com/Graphify-Labs/graphify.git
- **Local Location**: `~/.gemini/references/graphify`
- **Category**: Codebase Knowledge Graph & Token-Saving Assistant Skill
- **Directives**: Maps codebases, documentation, PDFs, images, and audio into persistent queryable knowledge graphs with god nodes, community detection (Leiden), and explicit/inferred edges. Automatically updates via local AST (`graphify update .`).
- **Usage Trigger**: Activate when exploring, querying, or analyzing codebases and architecture across projects. Available skill: `graphify` (installed globally in `~/.gemini/skills/graphify` and `~/.gemini/config/skills/graphify`).




