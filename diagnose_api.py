import google.generativeai as genai
import os
from helper import load_env, get_env_var
import sys

def diagnose():
    print("--- DIAGNOSTIC START ---")
    
    # 1. Check .env file existence
    if os.path.exists('.env'):
        print("[OK] .env file exists")
    else:
        print("[FAIL] .env file MISSING")
        return

    # 2. Load Env
    load_env()
    api_key = get_env_var('GEMINI_API_KEY')
    model_name = get_env_var('DEFAULT_MODEL')
    
    print(f"API Key loaded: {'Yes' if api_key else 'NO'}")
    if api_key:
        print(f"API Key prefix: {api_key[:5]}...")
    print(f"Target Model: {model_name}")
    
    if not api_key or api_key == 'your_gemini_api_key_here':
        print("[FAIL] Invalid API Key")
        return

    # 3. Configure
    print("Configuring Gemini...")
    try:
        genai.configure(api_key=api_key)
    except Exception as e:
        print(f"[FAIL] Configuration error: {e}")
        return

    # 4. Test Generation
    print(f"Attempting generation with {model_name}...")
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Test")
        print(f"[SUCCESS] Generation worked!")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"[FAIL] Generation failed: {e}")
        
        # 5. Fallback Test
        print("Attempting fallback to 'gemini-1.5-flash'...")
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content("Test")
            print(f"[SUCCESS] Fallback worked!")
        except Exception as e2:
            print(f"[FAIL] Fallback failed: {e2}")

if __name__ == "__main__":
    diagnose()
