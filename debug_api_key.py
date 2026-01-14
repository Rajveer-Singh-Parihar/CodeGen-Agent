import os
import sys
import google.generativeai as genai
from helper import load_env, get_env_var

def debug_api():
    log_file = "api_debug_log.txt"
    with open(log_file, "w") as f:
        f.write("--- API Debug Log ---\n")
        
        # 1. Load Environment
        f.write("1. Loading Environment...\n")
        load_env()
        api_key = get_env_var('GEMINI_API_KEY')
        
        if not api_key:
            f.write("ERROR: GEMINI_API_KEY not found in environment.\n")
            print("ERROR: GEMINI_API_KEY not found.")
            return
            
        f.write(f"API Key found: {api_key[:5]}...{api_key[-5:]}\n")
        
        # 2. Configure Gemini
        f.write("2. Configuring Gemini...\n")
        try:
            genai.configure(api_key=api_key)
            f.write("Configuration successful.\n")
        except Exception as e:
            f.write(f"ERROR during configuration: {str(e)}\n")
            print(f"Configuration Error: {e}")
            return

        # 3. List Models (Test Connection)
        f.write("3. Listing Models...\n")
        try:
            models = list(genai.list_models())
            f.write(f"Found {len(models)} models.\n")
            for m in models:
                if 'generateContent' in m.supported_generation_methods:
                    f.write(f" - {m.name}\n")
        except Exception as e:
            f.write(f"ERROR listing models: {str(e)}\n")
            print(f"Model List Error: {e}")
            # Continue to try generation anyway, sometimes list_models fails but generation works
            
        # 4. Test Generation
        f.write("4. Testing Generation...\n")
        try:
            model_name = get_env_var('DEFAULT_MODEL', 'gemini-2.0-flash')
            f.write(f"Using model: {model_name}\n")
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Say 'Hello' if you can hear me.")
            f.write(f"Response: {response.text}\n")
            print("SUCCESS: API is working!")
        except Exception as e:
            f.write(f"ERROR generating content: {str(e)}\n")
            print(f"Generation Error: {e}")

if __name__ == "__main__":
    debug_api()
