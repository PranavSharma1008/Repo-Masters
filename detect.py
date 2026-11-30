#!/usr/bin/env python3
"""
Repo-Masters: Automatic Project Domain Detector & Repository Mapper
Inspects a project workspace, identifies its tech stack and domain archetype,
and maps which Repo-Masters tools are Active, Excluded, or On-Demand.

Usage:
    python3 detect.py [path_to_project] [--init-memory] [--json]
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

# Repository Registry Definitions
UNIVERSAL_REPOS = [
    {
        "name": "Unslop",
        "url": "https://github.com/OPSHARP/unslop",
        "role": "Writing standard; eliminates AI filler, conversational fluff, and robotic tone.",
    },
    {
        "name": "Repo-Masters",
        "url": "https://github.com/PranavSharma1008/Repo-Masters.git",
        "role": "Central memory vault and repository registry across machines.",
    },
    {
        "name": "Graphify",
        "url": "https://github.com/Graphify-Labs/graphify.git",
        "role": "AST codebase knowledge graph; minimizes token consumption during code queries.",
    },
    {
        "name": "Diagram Design",
        "url": "https://github.com/cathrynlavery/diagram-design",
        "role": "52 editorial technical diagram styles for architecture, ER models, and flows.",
    },
]

WEB_SECURITY_REPOS = [
    {
        "name": "Cybersecurity Skills",
        "url": "https://github.com/mukul975/Anthropic-Cybersecurity-Skills",
        "role": "Web application security audits, JWT validation, OWASP protection, rate-limiting, and NoSQL injection checks.",
    }
]

DESKTOP_AGENT_REPOS = [
    {
        "name": "Microsoft OmniParser",
        "url": "https://github.com/microsoft/OmniParser",
        "role": "Screen bounding-box parser for icons and UI text coordinates.",
    },
    {
        "name": "ShowLab ShowUI",
        "url": "https://github.com/ShowLab/ShowUI",
        "role": "Vision-language model for desktop UI grounding and click navigation.",
    },
    {
        "name": "Anthropic Computer-Use Demo",
        "url": "https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo",
        "role": "Reference patterns for mouse/keyboard loops and execution safety gates.",
    },
    {
        "name": "Browser-Use",
        "url": "https://github.com/browser-use/browser-use",
        "role": "Autonomous browser agent for DOM pruning and coordinate clicking.",
    },
    {
        "name": "SYSTRAN Faster-Whisper",
        "url": "https://github.com/SYSTRAN/faster-whisper",
        "role": "Fast local Speech-to-Text on Apple Silicon M2 via CTranslate2.",
    },
    {
        "name": "RealtimeSTT",
        "url": "https://github.com/KoljaB/RealtimeSTT",
        "role": "Low-latency voice streaming with Voice Activity Detection (VAD).",
    },
    {
        "name": "Rhasspy Piper",
        "url": "https://github.com/rhasspy/piper",
        "role": "Fast local neural speech synthesis with zero cloud latency.",
    },
    {
        "name": "HuggingFace Smolagents",
        "url": "https://github.com/huggingface/smolagents",
        "role": "Python execution tool loop optimized for small local LLMs.",
    },
    {
        "name": "Awesome Harness Engineering",
        "url": "https://github.com/walkinglabs/awesome-harness-engineering",
        "role": "Maker-checker validation loops, autonomy gates, and eval suites.",
    },
    {
        "name": "Awesome LLM Apps",
        "url": "https://github.com/Shubhamsaboo/awesome-llm-apps.git",
        "role": "100+ production agent templates and RAG architectures.",
    },
    {
        "name": "Agent Memory",
        "url": "https://github.com/rohitg00/agentmemory",
        "role": "4-tier persistent memory consolidation (BM25, vector, graph).",
    },
    {
        "name": "OpenViking",
        "url": "https://github.com/volcengine/OpenViking",
        "role": "Hierarchical virtual filesystem context management.",
    },
    {
        "name": "Mem0",
        "url": "https://github.com/mem0ai/mem0",
        "role": "Adaptive long-term user preference and session entity extraction.",
    },
    {
        "name": "Letta",
        "url": "https://github.com/letta-ai/letta",
        "role": "OS-style memory hierarchy separating working context from disk.",
    },
    {
        "name": "Rumps",
        "url": "https://github.com/jpscaletti/rumps",
        "role": "macOS Cocoa NSStatusBar menu bar wrapper for background assistant status.",
    },
]

SCIENTIFIC_REPOS = [
    {
        "name": "Scientific Agent Skills",
        "url": "https://github.com/K-Dense-AI/scientific-agent-skills",
        "role": "170+ computational biology, chemistry, and genomics skills (RDKit, AutoDock, DESeq2).",
    }
]


def scan_project(project_path: Path):
    """Scans project files and dependencies to determine tech stack and domain."""
    project_path = project_path.resolve()
    if not project_path.exists() or not project_path.is_dir():
        print(f"Error: Directory '{project_path}' does not exist.")
        sys.exit(1)

    indicators = {
        "web_frontend": [],
        "web_backend": [],
        "database": [],
        "desktop_agent": [],
        "scientific": [],
        "languages": set(),
        "manifests": [],
    }

    # Search for manifest files (root and 1 level down e.g., client/server)
    candidate_manifests = [
        "package.json",
        "requirements.txt",
        "pyproject.toml",
        "Pipfile",
        "setup.py",
        "Cargo.toml",
        "go.mod",
        "pom.xml",
        "build.gradle",
    ]

    manifest_files = []
    for f in project_path.glob("*"):
        if f.is_file() and f.name in candidate_manifests:
            manifest_files.append(f)
    for sub in project_path.glob("*/"):
        if sub.is_dir() and sub.name not in [".git", "node_modules", ".venv", "venv", "__pycache__"]:
            for f in sub.glob("*"):
                if f.is_file() and f.name in candidate_manifests:
                    manifest_files.append(f)

    for m in manifest_files:
        rel = m.relative_to(project_path)
        indicators["manifests"].append(str(rel))

        if m.name == "package.json":
            indicators["languages"].add("JavaScript / TypeScript")
            try:
                with open(m, "r", encoding="utf-8", errors="ignore") as fp:
                    data = json.load(fp)
                    deps = {}
                    deps.update(data.get("dependencies", {}))
                    deps.update(data.get("devDependencies", {}))

                    # Frontend web
                    if any(k in deps for k in ["react", "react-dom", "vue", "svelte", "@angular/core", "next", "nuxt"]):
                        indicators["web_frontend"].append(f"React/Web framework ({rel})")
                    if any(k in deps for k in ["tailwindcss", "bootstrap", "sass"]):
                        indicators["web_frontend"].append(f"CSS Framework ({rel})")
                    if any(k in deps for k in ["leaflet", "react-leaflet", "mapbox-gl"]):
                        indicators["web_frontend"].append(f"Geospatial/Maps ({rel})")
                    if any(k in deps for k in ["vite", "webpack"]):
                        indicators["web_frontend"].append(f"Bundler ({rel})")

                    # Backend web
                    if any(k in deps for k in ["express", "koa", "fastify", "nestjs"]):
                        indicators["web_backend"].append(f"Node.js Web Framework ({rel})")
                    if any(k in deps for k in ["socket.io", "socket.io-client"]):
                        indicators["web_backend"].append(f"WebSocket Engine ({rel})")
                    if any(k in deps for k in ["jsonwebtoken", "bcrypt", "bcryptjs", "passport"]):
                        indicators["web_backend"].append(f"Authentication ({rel})")

                    # Database
                    if any(k in deps for k in ["mongoose", "mongodb"]):
                        indicators["database"].append("MongoDB Atlas")
                    if any(k in deps for k in ["pg", "mysql2", "sequelize", "typeorm", "prisma"]):
                        indicators["database"].append("SQL / Relational DB")

            except Exception:
                pass

        elif m.name in ["requirements.txt", "pyproject.toml", "Pipfile", "setup.py"]:
            indicators["languages"].add("Python")
            try:
                content = m.read_text(encoding="utf-8", errors="ignore").lower()

                # Desktop Agent / Voice / Vision
                if any(x in content for x in ["ollama", "smolagents", "browser_use", "browser-use"]):
                    indicators["desktop_agent"].append("Local LLM / Agent Harness")
                if any(x in content for x in ["speechrecognition", "faster-whisper", "faster_whisper", "realtimestt"]):
                    indicators["desktop_agent"].append("Speech-to-Text (STT)")
                if any(x in content for x in ["piper", "pyttsx3"]):
                    indicators["desktop_agent"].append("Text-to-Speech (TTS)")
                if any(x in content for x in ["pyautogui", "pynput", "mouse", "keyboard", "omniparser"]):
                    indicators["desktop_agent"].append("Desktop Automation / GUI Grounding")
                if "rumps" in content:
                    indicators["desktop_agent"].append("macOS Cocoa Menu Bar Wrapper")

                # Web Python
                if any(x in content for x in ["fastapi", "django", "flask", "tornado"]):
                    indicators["web_backend"].append("Python Web Framework")
                if any(x in content for x in ["sqlalchemy", "pymongo", "motor"]):
                    indicators["database"].append("Python ORM / ODM")

                # Scientific
                if any(x in content for x in ["rdkit", "biopython", "deseq2", "qiime2", "scanpy"]):
                    indicators["scientific"].append("Bioinformatics / Molecular Modeling")

            except Exception:
                pass

    # Classify Domain
    is_desktop_agent = len(indicators["desktop_agent"]) > 0
    has_web_frontend = len(indicators["web_frontend"]) > 0
    is_web = has_web_frontend or len(indicators["web_backend"]) > 0 or len(indicators["database"]) > 0
    is_scientific = len(indicators["scientific"]) > 0

    # If it has desktop agent markers and no dedicated web frontend, classify as desktop agent
    # (FastAPI/Flask are commonly used for local IPC / companion APIs in desktop agents)
    if is_desktop_agent and not has_web_frontend:
        domain = "Autonomous Desktop AI Assistant System"
        archetype = "desktop_agent"
    elif is_web and not is_desktop_agent:
        domain = "Full-Stack Web Application & Database System"
        archetype = "web_system"
    elif is_scientific:
        domain = "Computational Science & Research System"
        archetype = "scientific"
    elif is_web and is_desktop_agent:
        domain = "Hybrid AI Agent & Web Application"
        archetype = "hybrid"
    else:
        domain = "General Application / Core Utility"
        archetype = "general"

    # Repository Mapping Decisions
    active_repos = list(UNIVERSAL_REPOS)
    excluded_repos = []
    on_demand_repos = []

    if archetype == "web_system":
        active_repos.extend(WEB_SECURITY_REPOS)
        excluded_repos.extend(DESKTOP_AGENT_REPOS)
        on_demand_repos.extend(SCIENTIFIC_REPOS)
    elif archetype == "desktop_agent":
        active_repos.extend(DESKTOP_AGENT_REPOS)
        on_demand_repos.extend(WEB_SECURITY_REPOS)
        on_demand_repos.extend(SCIENTIFIC_REPOS)
    elif archetype == "scientific":
        active_repos.extend(SCIENTIFIC_REPOS)
        on_demand_repos.extend(WEB_SECURITY_REPOS)
        excluded_repos.extend(DESKTOP_AGENT_REPOS)
    else:
        on_demand_repos.extend(WEB_SECURITY_REPOS)
        on_demand_repos.extend(DESKTOP_AGENT_REPOS)
        on_demand_repos.extend(SCIENTIFIC_REPOS)

    return {
        "project_name": project_path.name,
        "project_path": str(project_path),
        "domain": domain,
        "archetype": archetype,
        "indicators": indicators,
        "active_repos": active_repos,
        "excluded_repos": excluded_repos,
        "on_demand_repos": on_demand_repos,
    }


def generate_memory_content(scan: dict) -> str:
    """Generates a structured MEMORY.md file based on scan results."""
    name = scan["project_name"]
    domain = scan["domain"]
    active = "\n".join([f"- **{r['name']}**: {r['role']}" for r in scan["active_repos"]])
    excluded = "\n".join([f"- **{r['name']}**: Excluded (Zero bleed-over for this domain)" for r in scan["excluded_repos"]]) if scan["excluded_repos"] else "None (Universal scoping applies)"

    tech_stack = []
    ind = scan["indicators"]
    if ind["languages"]:
        tech_stack.append(f"- **Languages**: {', '.join(ind['languages'])}")
    if ind["web_frontend"]:
        tech_stack.append(f"- **Frontend**: {', '.join(set(ind['web_frontend']))}")
    if ind["web_backend"]:
        tech_stack.append(f"- **Backend**: {', '.join(set(ind['web_backend']))}")
    if ind["database"]:
        tech_stack.append(f"- **Database**: {', '.join(set(ind['database']))}")
    if ind["desktop_agent"]:
        tech_stack.append(f"- **Agent Capabilities**: {', '.join(set(ind['desktop_agent']))}")

    stack_section = "\n".join(tech_stack) if tech_stack else "- Standard development environment"

    return f"""# Project Memory: {name}

## 1. Project Overview
- **Project Name**: {name}
- **Detected Domain**: {domain}
- **Architectural Scope**: {scan['archetype']}

## 2. Tech Stack
{stack_section}

## 3. Active Repositories & Tools
{active}

## 4. Forbidden / Excluded Repositories (Strict Zero Bleed-Over)
{excluded}

## 5. Architectural Decisions
- Memory and tool scope initialized automatically by Repo-Masters detector.

## 6. Completed Features
- Initial project workspace initialized.

## 7. Known Bugs
- None recorded.

## 8. Pending Tasks
- Define next milestone.
"""


def main():
    parser = argparse.ArgumentParser(description="Repo-Masters Automatic Project Domain Detector")
    parser.add_argument("path", nargs="?", default=".", help="Path to project directory (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    parser.add_argument("--init-memory", action="store_true", help="Automatically generate MEMORY.md in the project directory")

    args = parser.parse_args()
    scan = scan_project(Path(args.path))

    if args.json:
        print(json.dumps(scan, indent=2))
        return

    print("=" * 65)
    print(f"  Repo-Masters: Automatic Project Detector")
    print("=" * 65)
    print(f"📁 Project Name  : {scan['project_name']}")
    print(f"📍 Project Path  : {scan['project_path']}")
    print(f"🏷️ Detected Domain: {scan['domain']}")
    print(f"⚙️ Archetype      : {scan['archetype']}")
    print("-" * 65)

    print("\n✅ ACTIVE TOOLS & REPOSITORIES:")
    for r in scan["active_repos"]:
        print(f"  • {r['name']:<24}: {r['role']}")

    if scan["excluded_repos"]:
        print("\n❌ FORBIDDEN / EXCLUDED TOOLS (Strict Zero Bleed-Over):")
        for r in scan["excluded_repos"]:
            print(f"  • {r['name']:<24}: Excluded from this domain")

    if scan["on_demand_repos"]:
        print("\n⚙️ ON-DEMAND REPOSITORIES (Activate Only When Explicitly Requested):")
        for r in scan["on_demand_repos"]:
            print(f"  • {r['name']:<24}: {r['role']}")

    print("\n" + "=" * 65)

    if args.init_memory:
        mem_path = Path(scan["project_path"]) / "MEMORY.md"
        if mem_path.exists():
            print(f"⚠️  MEMORY.md already exists at {mem_path}. Skipping overwrite.")
        else:
            mem_path.write_text(generate_memory_content(scan), encoding="utf-8")
            print(f"✓ Created project memory at: {mem_path}")


if __name__ == "__main__":
    main()
