from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def root():
    return {"project": "Forge Forward", "status": "live", "powered_by": ["InsForge", "Opsera", "Claude"]}
