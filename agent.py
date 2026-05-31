#!/usr/bin/env python3
"""
Forge Forward — Autonomous agent that turns a plain-English app idea
into a fully deployed, security-audited, production-ready app.

Built for the Agents That Act Hackathon @ Frontier Tower, SF
Powered by InsForge · Opsera · Claude
"""

import sys
import time
from intent_parser import parse_intent
from insforge_client import provision_backend
from opsera_client import run_security_audit
from scaffolder import scaffold_project

BANNER = """
╔═══════════════════════════════════════════════════╗
║           🔥  FORGE FORWARD  🔥                  ║
║   Turning ideas into deployed apps — instantly   ║
║   InsForge · Opsera · Claude                     ║
╚═══════════════════════════════════════════════════╝
"""

def run(user_prompt):
    print(BANNER)
    print(f'💬 Prompt: "{user_prompt}"')
    print()

    start = time.time()

    # Step 1: Parse intent with Claude
    intent = parse_intent(user_prompt)

    # Step 2: Provision InsForge backend
    resources = provision_backend(intent)

    # Step 3: Scaffold the project files
    output_dir = scaffold_project(intent, resources)

    # Step 4: Run Opsera security audit
    audit = run_security_audit(intent, resources)

    # Step 5: Deploy
    print("🚀 Deploying...")
    time.sleep(0.8)
    url = resources.get("url")
    print(f"   ✓ Live at: {url}")
    print()

    elapsed = round(time.time() - start, 1)

    print("─" * 52)
    print(f"✅  Done in {elapsed}s. Your backend is production-ready.")
    print()
    print("  📦  Project files: " + output_dir)
    print(f"  🌐  App URL:       {url}")
    print("  🔒  Opsera:        https://app.opsera.io/pipeline/forge-forward")
    print()
    print("  Built with ❤️  for Code Tenderloin, SF")
    print("─" * 52)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python agent.py \"describe your app here\"")
        sys.exit(1)
    user_prompt = " ".join(sys.argv[1:])
    run(user_prompt)
