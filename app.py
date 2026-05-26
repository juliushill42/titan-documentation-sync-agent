from fastapi import FastAPI
from agent import Agent40
app = FastAPI(title="Documentation-Sync-Agent")
agent = Agent40()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
