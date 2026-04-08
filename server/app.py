from fastapi import FastAPI, Request
from env import SOCEnvironment
from models import Action

app = FastAPI()
soc_env = SOCEnvironment()

@app.post("/reset")
async def reset(request: Request):
    # The validation script sends an empty JSON payload during the ping test
    body = await request.json() if await request.body() else {}
    task_id = body.get("task_id", "task_1_triage")
    
    obs = soc_env.reset(task_id)
    return {"observation": obs.model_dump()}

@app.post("/step")
async def step(action: Action):
    # Receives the action from the external agent and executes it
    obs, reward, done, info = soc_env.step(action)
    return {
        "observation": obs.model_dump(), 
        "reward": reward.score_delta, 
        "done": done, 
        "info": info
    }

@app.get("/health")
def health():
    return {"status": "ok"}