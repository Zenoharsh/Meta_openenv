import os
import json
from openai import OpenAI
from env import SOCEnvironment
from tasks import evaluate_environment
from models import Action

# 1. Load Hackathon Required Environment Variables
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini") # Fallback model for testing
HF_TOKEN = os.getenv("HF_TOKEN", os.getenv("OPENAI_API_KEY")) # Fallback to standard OpenAI key if HF_TOKEN isn't set

# 2. Initialize the OpenAI Client strictly using the required variables
client = OpenAI(
    base_url=API_BASE_URL,
    api_key=HF_TOKEN
)

def run_agent_on_task(env: SOCEnvironment, task_id: str) -> float:
    print(f"\n--- Starting {task_id} ---")
    observation = env.reset(task_id)
    done = False
    
    # The System Prompt: Engineering the agent's behavior
    system_prompt = """
    You are an elite, autonomous Security Operations Center (SOC) Analyst.
    Your job is to protect the network by analyzing SIEM logs and taking decisive action.
    
    AVAILABLE ACTIONS:
    - INVESTIGATE
    - BLOCK_IP
    - ISOLATE_HOST
    - DISMISS_ALERT
    - ESCALATE_TO_HUMAN
    
    You MUST respond with ONLY valid JSON matching this schema:
    {
      "action_type": "ONE_OF_THE_AVAILABLE_ACTIONS",
      "target_ip": "IP_ADDRESS_OR_null"
    }
    """
    
    while not done:
        # Convert our strict Pydantic observation into a JSON string for the LLM
        obs_json = observation.model_dump_json(indent=2)
        user_prompt = f"Current State:\n{obs_json}\n\nWhat is your next action?"
        
        try:
            # 3. Call the LLM with JSON mode forced
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"},
                temperature=0.1 # Keep it low for deterministic, logical execution
            )
            
            # 4. Parse the LLM output directly back into our Pydantic Action model
            raw_reply = response.choices[0].message.content
            action_dict = json.loads(raw_reply)
            action = Action(**action_dict)
            
            print(f"Agent Action  -> {action.action_type.value} on {action.target_ip}")
            
            # 5. Execute the action in our environment engine
            observation, reward, done, info = env.step(action)
            print(f"System Output -> {info['msg']}")
            
        except Exception as e:
            print(f"Agent pipeline error or invalid JSON generated: {e}")
            break
            
    # 6. Run the final state through your ruthless deterministic graders
    score = evaluate_environment(env, task_id)
    print(f"Task Score: {score}/1.0")
    return score

if __name__ == "__main__":
    if not HF_TOKEN:
        print("WARNING: HF_TOKEN (or OPENAI_API_KEY) environment variable not set. API calls will fail.")
        
    env = SOCEnvironment()
    tasks = ["task_1_triage", "task_2_false_positive", "task_3_kill_chain"]
    total_score = 0.0
    
    print("Initializing SOC Agent Pipeline...")
    for task in tasks:
        score = run_agent_on_task(env, task)
        total_score += score
        
    print(f"\n=== FINAL EVALUATION ===")
    print(f"Total Architecture Score: {total_score}/{len(tasks)}.0")