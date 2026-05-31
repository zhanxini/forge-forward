🔥 Forge Forward
An autonomous AI agent that turns a first-time developer's idea into a fully deployed, production-ready app — in under 60 seconds.

Built for the Agents That Act Hackathon @ Frontier Tower, SF
Powered by InsForge · Opsera · Claude


The Problem
Organizations like Code Tenderloin teach coding to underserved SF residents — people who can now write Python and build front-ends, but still hit a wall the moment they need a backend. Setting up auth, a database, storage, and a deployment pipeline can take days even for experienced engineers.

That wall kills momentum. Forge Forward tears it down.


What It Does
Forge Forward is a Python agent that takes a plain-English app description from a first-time developer and autonomously:

Understands the intent — extracts features, data models, and auth requirements
Provisions a full backend via InsForge — PostgreSQL DB, JWT auth, S3 storage, edge functions, model gateway
Scaffolds the codebase — generates project structure, API routes, and environment config
Runs a security & compliance audit via Opsera — catches vulnerabilities before the first commit
Deploys and returns a live URL — with an Opsera pipeline wired up for CI/CD

All from a single prompt. No dashboards. No manual config. No DevOps degree required.


Demo
"Build me a chess app where users can log in, play games, and see their match history."

$ python agent.py "Build me a chess app where users can log in, play games, and see their match history"

🧠 Analyzing intent...

   → Auth required: yes (JWT)

   → Data models: User, Game, Move

   → Storage: game replays (S3)

   → AI features: move suggestions (model gateway)

🔧 Provisioning InsForge backend...

   ✓ PostgreSQL database created

   ✓ Auth configured (JWT + OAuth)

   ✓ S3 storage bucket ready

   ✓ Edge functions deployed

   ✓ Model gateway connected

📁 Scaffolding project...

   ✓ /src/api/  — routes generated

   ✓ /src/models/ — User, Game, Move

   ✓ .env — pre-filled with InsForge credentials

   ✓ README.md — generated for your project

🔒 Running Opsera security audit...

   ✓ No hardcoded secrets detected

   ✓ SQL injection patterns: clean

   ✓ Auth flow validated

   ✓ DORA pipeline wired

🚀 Deploying...

   ✓ Live at: https://chess-app-abc123.insforge.app

✅ Done in 47 seconds. Your backend is production-ready.


Architecture
User Prompt (plain English)

        │

        ▼

  ┌─────────────┐

  │  Claude AI  │  ← Intent extraction, code generation

  │   (Brain)   │

  └──────┬──────┘

         │

    ┌────┴────┐

    │         │

    ▼         ▼

┌────────┐  ┌─────────┐

│InsForge│  │ Opsera  │

│Backend │  │ AppSec  │

│Infra   │  │ + CI/CD │

└────────┘  └─────────┘

    │             │

    └──────┬──────┘

           ▼

    Live Deployed App

    + Security Report

    + Pipeline Dashboard


Tech Stack
Layer
Tool
Agent Brain
Claude API (claude-sonnet-4)
Backend Infra
InsForge (DB, auth, storage, functions)
DevSecOps
Opsera (AppSec agents, CI/CD, DORA metrics)
Language
Python 3.11+
Interface
CLI



Quickstart
git clone https://github.com/YOUR_USERNAME/forge-forward

cd forge-forward

pip install -r requirements.txt

cp .env.example .env

# Add your ANTHROPIC_API_KEY, INSFORGE_API_KEY, OPSERA_API_KEY

python agent.py "describe your app here"


Project Structure
forge-forward/

├── agent.py              # Main agent entrypoint

├── intent_parser.py      # Claude-powered intent extraction

├── insforge_client.py    # InsForge provisioning client

├── opsera_client.py      # Opsera security + pipeline client

├── scaffolder.py         # Project file generation

├── requirements.txt

├── .env.example

└── README.md


Impact
🏘️ Built with Code Tenderloin students in mind — SF nonprofit teaching coding to underserved residents
⚡ Reduces backend setup from days to under 60 seconds
🔒 Every generated app ships security-audited by default
🌉 Bridges the gap between "I learned to code" and "I shipped a real product"


Built By
Zhanxi — CTO · EM · Backend Engineer · Lead Code Instructor @ Code Tenderloin
Agents That Act Hackathon, Frontier Tower SF, 2026
