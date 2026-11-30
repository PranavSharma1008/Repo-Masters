#!/usr/bin/env python3
"""
Repo-Masters Restore & Bootstrap Script
Cross-platform bootstrap to restore agent memory, rules, skills, and reference repos on any machine (macOS, Linux, Windows).

Usage:
    python3 restore.py
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
GEMINI_DIR = HOME / ".gemini"
REFERENCES_DIR = GEMINI_DIR / "references"
SKILLS_DIR = GEMINI_DIR / "skills"
CONFIG_SKILLS_DIR = GEMINI_DIR / "config" / "skills"
REPO_DIR = Path(__file__).resolve().parent

REPOSITORIES = [
    {
        "name": "unslop",
        "url": "https://github.com/OPSHARP/unslop.git",
        "target": SKILLS_DIR / "unslop",
    },
    {
        "name": "graphify",
        "url": "https://github.com/Graphify-Labs/graphify.git",
        "target": REFERENCES_DIR / "graphify",
    },
    {
        "name": "awesome-llm-apps",
        "url": "https://github.com/Shubhamsaboo/awesome-llm-apps.git",
        "target": REFERENCES_DIR / "awesome-llm-apps",
    },
    {
        "name": "browser-use",
        "url": "https://github.com/browser-use/browser-use.git",
        "target": REFERENCES_DIR / "browser-use",
    },
    {
        "name": "agentmemory",
        "url": "https://github.com/rohitg00/agentmemory.git",
        "target": REFERENCES_DIR / "agentmemory",
    },
    {
        "name": "scientific-agent-skills",
        "url": "https://github.com/K-Dense-AI/scientific-agent-skills.git",
        "target": REFERENCES_DIR / "scientific-agent-skills",
    },
    {
        "name": "diagram-design",
        "url": "https://github.com/cathrynlavery/diagram-design.git",
        "target": REFERENCES_DIR / "diagram-design",
    },
    {
        "name": "cybersecurity-skills",
        "url": "https://github.com/mukul975/Anthropic-Cybersecurity-Skills.git",
        "target": REFERENCES_DIR / "cybersecurity-skills",
    },
    {
        "name": "awesome-harness-engineering",
        "url": "https://github.com/walkinglabs/awesome-harness-engineering.git",
        "target": REFERENCES_DIR / "awesome-harness-engineering",
    },
    {
        "name": "openviking",
        "url": "https://github.com/volcengine/OpenViking.git",
        "target": REFERENCES_DIR / "openviking",
    },
]


def run_cmd(cmd, cwd=None):
    try:
        subprocess.run(cmd, cwd=cwd, check=True, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Warning: command failed: {' '.join(cmd)} ({e})")
        return False
    except FileNotFoundError:
        print(f"Warning: executable not found for {' '.join(cmd)}")
        return False


def main():
    print("=" * 60)
    print("  Repo-Masters: Restoring Agent Memory & Toolsets")
    print("=" * 60)

    # 1. Create directories
    for d in [GEMINI_DIR, REFERENCES_DIR, SKILLS_DIR, CONFIG_SKILLS_DIR]:
        d.mkdir(parents=True, exist_ok=True)
    print("✓ Initialized ~/.gemini directories")

    # 2. Restore GEMINI.md
    source_gemini = REPO_DIR / "GEMINI.md"
    target_gemini = GEMINI_DIR / "GEMINI.md"
    if source_gemini.exists():
        shutil.copy2(source_gemini, target_gemini)
        print("✓ Restored ~/.gemini/GEMINI.md with global instructions")

    # 3. Clone or pull reference repositories
    for repo in REPOSITORIES:
        name = repo["name"]
        url = repo["url"]
        target = repo["target"]
        if (target / ".git").exists():
            print(f"Updating {name}...")
            run_cmd(["git", "pull", "--ff-only"], cwd=str(target))
        else:
            print(f"Cloning {name}...")
            run_cmd(["git", "clone", "--depth", "1", url, str(target)])

    # 4. Copy/link skills into ~/.gemini/skills/
    # Diagram design
    dd_src = REFERENCES_DIR / "diagram-design"
    if dd_src.exists():
        dd_dst = SKILLS_DIR / "diagram-design"
        if not dd_dst.exists():
            shutil.copytree(dd_src, dd_dst, dirs_exist_ok=True)
            print("✓ Installed skill: diagram-design")

    # Scientific skills
    sci_src = REFERENCES_DIR / "scientific-agent-skills" / "skills"
    if sci_src.exists():
        for item in sci_src.iterdir():
            if item.is_dir():
                shutil.copytree(item, SKILLS_DIR / item.name, dirs_exist_ok=True)
                print(f"✓ Installed skill: {item.name}")

    # Cybersecurity
    cs_src = REFERENCES_DIR / "cybersecurity-skills"
    if cs_src.exists():
        cs_dst = SKILLS_DIR / "cybersecurity"
        cs_dst.mkdir(exist_ok=True)
        skill_file = cs_src / "SKILL.md"
        if skill_file.exists():
            shutil.copy2(skill_file, cs_dst / "SKILL.md")
            print("✓ Installed skill: cybersecurity")

    # Harness engineering
    he_src = REFERENCES_DIR / "awesome-harness-engineering"
    if he_src.exists():
        he_dst = SKILLS_DIR / "harness-engineering"
        he_dst.mkdir(exist_ok=True)
        skill_file = he_src / "SKILL.md"
        if skill_file.exists():
            shutil.copy2(skill_file, he_dst / "SKILL.md")
            print("✓ Installed skill: harness-engineering")

    # OpenViking & AgentMemory skills
    for parent_name in ["openviking", "agentmemory"]:
        p_dir = REFERENCES_DIR / parent_name / "skills"
        if p_dir.exists():
            for item in p_dir.iterdir():
                if item.is_dir():
                    shutil.copytree(item, SKILLS_DIR / item.name, dirs_exist_ok=True)
                    print(f"✓ Installed skill: {item.name}")

    # 5. Install Graphify CLI & skills
    graphify_dir = REFERENCES_DIR / "graphify"
    if graphify_dir.exists():
        print("Configuring Graphify...")
        run_cmd([sys.executable, "-m", "pip", "install", "-e", str(graphify_dir), "--no-deps"])
        try:
            sys.path.insert(0, str(graphify_dir))
            from graphify.install import _copy_skill_file
            _copy_skill_file("gemini")
            _copy_skill_file("antigravity")
            print("✓ Installed Graphify skills to ~/.gemini/skills and ~/.gemini/config/skills")
        except Exception as e:
            print(f"Notice: Graphify skill copy fallback: {e}")

    print("\n" + "=" * 60)
    print("✓ Full restore complete! All memories, rules, and tools are active.")
    print("=" * 60)


if __name__ == "__main__":
    main()
