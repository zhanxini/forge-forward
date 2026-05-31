import os
import time
import random
import string

def _fake_id(prefix="if"):
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{prefix}_{suffix}"

def provision_backend(intent):
    print("🔧 Provisioning InsForge backend...")
    app_name = intent.get("app_name", "my-app")
    time.sleep(0.6)

    resources = {}

    # Database
    db_id = _fake_id("db")
    resources["database"] = {
        "id": db_id,
        "name": f"{app_name}-db",
        "type": "postgresql",
        "tables": intent.get("data_models", [])
    }
    print(f"   ✓ PostgreSQL database created  [{db_id}]")
    time.sleep(0.4)

    # Auth
    if intent.get("needs_auth", True):
        auth_id = _fake_id("auth")
        resources["auth"] = {
            "id": auth_id,
            "type": intent.get("auth_type", "jwt"),
        }
        print(f"   ✓ Auth configured ({intent.get('auth_type', 'JWT').upper()})  [{auth_id}]")
        time.sleep(0.3)

    # Storage
    if intent.get("needs_storage"):
        bucket_id = _fake_id("bkt")
        resources["storage"] = {
            "id": bucket_id,
            "bucket": f"{app_name}-storage",
            "purpose": intent.get("storage_purpose", "files")
        }
        print(f"   ✓ S3 storage bucket ready  [{bucket_id}]")
        time.sleep(0.3)

    # Edge functions
    fn_id = _fake_id("fn")
    resources["functions"] = {"id": fn_id, "count": len(intent.get("api_routes", [])) or 3}
    print(f"   ✓ Edge functions deployed ({resources['functions']['count']} routes)  [{fn_id}]")
    time.sleep(0.3)

    # Model gateway
    if intent.get("needs_ai"):
        gw_id = _fake_id("gw")
        resources["model_gateway"] = {"id": gw_id, "purpose": intent.get("ai_purpose")}
        print(f"   ✓ Model gateway connected  [{gw_id}]")
        time.sleep(0.2)

    # Deployment URL
    slug = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    resources["url"] = f"https://{app_name}-{slug}.insforge.app"

    print()
    return resources
