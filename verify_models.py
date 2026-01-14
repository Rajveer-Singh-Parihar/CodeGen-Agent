import google.generativeai as genai
from helper import load_env, get_env_var
import sys

def test_model(model_name):
    print(f"\nTesting model: {model_name}...")
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Reply with 'OK'")
        print(f"[SUCCESS] {model_name} works! Response: {response.text.strip()}")
        return True
    except Exception as e:
        print(f"[FAIL] {model_name} failed: {e}")
        return False

def main():
    load_env()
    api_key = get_env_var('GEMINI_API_KEY')
    if not api_key:
        print("Error: API Key not found")
        return

    genai.configure(api_key=api_key)
    
    models_to_test = [
        'gemini-1.5-flash',
        'gemini-1.5-pro',
        'gemini-pro',
        'gemini-flash-latest'
    ]
    
    working_models = []
    for m in models_to_test:
        if test_model(m):
            working_models.append(m)
            
    print("\n" + "="*30)
    if working_models:
        print(f"Working models: {', '.join(working_models)}")
        print(f"Recommendation: Use '{working_models[0]}' in .env")
    else:
        print("No models worked. Please check your API key quota.")

if __name__ == "__main__":
    main()
