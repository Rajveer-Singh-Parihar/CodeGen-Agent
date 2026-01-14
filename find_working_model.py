import google.generativeai as genai
from helper import load_env, get_env_var
import sys
import time

def find_working_model():
    load_env()
    api_key = get_env_var('GEMINI_API_KEY')
    genai.configure(api_key=api_key)
    
    print("Listing models...")
    try:
        all_models = list(genai.list_models())
    except Exception as e:
        print(f"Error listing models: {e}")
        return

    # Filter for generateContent support
    candidates = [m.name for m in all_models if 'generateContent' in m.supported_generation_methods]
    
    # Prioritize flash models
    candidates.sort(key=lambda x: 'flash' not in x)
    
    print(f"Found {len(candidates)} candidate models.")
    
    for model_name in candidates:
        # Strip 'models/' prefix if present for cleaner display, but use full name for instantiation if needed
        short_name = model_name.replace('models/', '')
        
        print(f"Testing {short_name}...", end='', flush=True)
        try:
            model = genai.GenerativeModel(short_name)
            response = model.generate_content("Hi")
            print(f" [SUCCESS]")
            print(f"\n>>> FOUND WORKING MODEL: {short_name}")
            
            # Save to .env immediately
            update_env(short_name)
            return
            
        except Exception as e:
            print(f" [FAIL] {e}")
            time.sleep(1) # Avoid rate limits during scan

def update_env(model_name):
    env_path = '.env'
    with open(env_path, 'r') as f:
        lines = f.readlines()
    
    with open(env_path, 'w') as f:
        for line in lines:
            if line.startswith('DEFAULT_MODEL='):
                f.write(f"DEFAULT_MODEL={model_name}\n")
            else:
                f.write(line)
    print(f"Updated .env with DEFAULT_MODEL={model_name}")

if __name__ == "__main__":
    find_working_model()
