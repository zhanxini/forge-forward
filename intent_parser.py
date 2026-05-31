import anthropic
import json

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are an expert software architect. Given a plain-English app description from a first-time developer, extract the technical requirements as JSON.

Return ONLY valid JSON, no markdown, no explanation. Schema:
{
  "app_name": "short-kebab-case-name",
  "app_title": "Human Readable Title",
  "description": "one sentence description",
  "needs_auth": true,
  "auth_type": "jwt" or "oauth" or "both",
  "data_models": ["ModelName", ...],
  "needs_storage": true or false,
  "storage_purpose": "what files are stored",
  "needs_ai": true or false,
  "ai_purpose": "what the AI feature does",
  "api_routes": [
    {"method": "GET", "path": "/resource", "description": "what it does"},
    ...
  ],
  "features": ["feature 1", "feature 2", ...]
}"""

def parse_intent(user_prompt):
    print("🧠 Analyzing intent...")
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}]
    )
    raw = response.content[0].text.strip()
    raw = raw.replace("```json", "").replace("``", "").strip()
    start = raw.index("{")
    end = raw.rindex("}") + 1
    intent = json.loads(raw[start:end])

    print(f"   → Auth required: {'yes (' + intent.get('auth_type', 'jwt') + ')' if intent.get('needs_auth') else 'no'}")
    print(f"   → Data models: {', '.join(intent.get('data_models', []))}")
    if intent.get("needs_storage"):
        print(f"   → Storage: {intent.get('storage_purpose', 'files')}")
    if intent.get("needs_ai"):
        print(f"   → AI features: {intent.get('ai_purpose', 'model gateway')}")
    print()
    return intent
