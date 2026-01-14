"""
Demo UI for the Coding Agent
"""
import os
import sys
import time
from helper import get_env_var, validate_env, load_env
from ai_generator import CodeGenerator

# Load environment variables
load_env()


# Configure console encoding for Windows
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass


def print_banner():
    """
    Print a welcome banner for the coding agent
    """
    banner = """
============================================================
                                                          
              CODING AGENT DEMO UI                  
                                                          
         Your AI-Powered Coding Assistant                 
                                                          
============================================================
    """
    print(banner)


def print_menu():
    """
    Print the main menu options
    """
    menu = """
Available Commands:
  1. Generate Code      - Create code from natural language description
  2. Debug Code         - Analyze and fix code issues
  3. Explain Code       - Get detailed code explanations
  4. Refactor Code      - Improve code structure and quality
  5. Settings           - View/modify agent settings
  6. Exit               - Close the application

"""
    print(menu)


def show_settings():
    """
    Display current agent settings
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("="*60)
    print("CURRENT SETTINGS")
    print("="*60)
    
    agent_name = get_env_var('AGENT_NAME', 'CodingAgent')
    model = get_env_var('DEFAULT_MODEL', 'gemini-pro')
    temperature = get_env_var('TEMPERATURE', '0.7')
    max_tokens = get_env_var('MAX_TOKENS', '2000')
    verbose = get_env_var('VERBOSE', 'true')
    
    print(f"\nAgent Name:      {agent_name}")
    print(f"Default Model:   {model}")
    print(f"Temperature:     {temperature}")
    print(f"Max Tokens:      {max_tokens}")
    print(f"Verbose Mode:    {verbose}")
    
    # Check API key status
    gemini_key = get_env_var('GEMINI_API_KEY', '')
    
    print(f"\nAPI Keys Status:")
    print(f"  Gemini API:    {'[OK] Configured' if gemini_key and gemini_key != 'your_gemini_api_key_here' else '[NOT SET] Not configured'}")
    
    print("="*60)
    print("\nPress Enter to continue...")
    input()


def generate_code_demo():
    """
    Demo for code generation with AI
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("="*60)
    print("AI CODE GENERATION")
    print("="*60)
    print("\nDescribe what code you want to generate.")
    print("Examples:")
    print("  - Create a function that draws emoji")
    print("  - Make a function to calculate fibonacci numbers")
    print("  - Write a class for managing a todo list")
    print("\n" + "-"*60)
    
    # Get user input
    user_prompt = input("\nWhat code do you want to generate? ").strip()
    
    if not user_prompt:
        print("\n[ERROR] No prompt provided. Returning to menu...")
        time.sleep(2)
        return
    
    print("\n" + "="*60)
    print("GENERATING CODE...")
    print("="*60)
    print("\nPlease wait, AI is generating your code...\n")
    
    # Initialize AI generator
    generator = CodeGenerator()
    
    # Generate code
    code = generator.generate_code(user_prompt)
    
    # Create filename from prompt (sanitize)
    filename = "generated_" + "".join(c if c.isalnum() else "_" for c in user_prompt[:30].lower()) + ".py"
    
    # Save to file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(code)
    
    # Display the code
    os.system('cls' if os.name == 'nt' else 'clear')
    print("="*60)
    print("GENERATED CODE")
    print("="*60)
    print(f"\nPrompt: {user_prompt}\n")
    print("Generated Code:")
    print("-" * 60)
    print(code)
    print("-" * 60)
    print(f"\n[SUCCESS] Code generated and saved to: {filename}")
    print("\nPress Enter to continue...")
    input()


def get_multiline_input(prompt_text="Enter/Paste your code. Ctrl+Z (Windows) or Ctrl+D (Unix) to save it."):
    """
    Capture multi-line input from the user
    """
    print(f"\n{prompt_text}")
    print("Press Enter then Ctrl+Z (Windows) or Ctrl+D (Linux/Mac) to finish:\n")
    contents = []
    try:
        while True:
            line = input()
            contents.append(line)
    except EOFError:
        pass
    return "\n".join(contents)


def debug_code_demo():
    """
    Demo for code debugging
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("="*60)
    print("CODE DEBUGGING")
    print("="*60)
    
    code = get_multiline_input("Paste the code you want to debug:")
    
    if not code.strip():
        print("\n[ERROR] No code provided. Returning to menu...")
        time.sleep(2)
        return

    print("\n" + "="*60)
    print("ANALYZING CODE...")
    print("="*60)
    print("\nPlease wait, AI is analyzing your code...\n")
    
    generator = CodeGenerator()
    result = generator.debug_code(code)
    
    print("-" * 60)
    print(result)
    print("-" * 60)
    print("\n[SUCCESS] Analysis complete!")
    print("\nPress Enter to continue...")
    input()


def explain_code_demo():
    """
    Demo for code explanation
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("="*60)
    print("CODE EXPLANATION")
    print("="*60)
    
    code = get_multiline_input("Paste the code you want explained:")
    
    if not code.strip():
        print("\n[ERROR] No code provided. Returning to menu...")
        time.sleep(2)
        return

    print("\n" + "="*60)
    print("EXPLAINING CODE...")
    print("="*60)
    print("\nPlease wait, AI is generating explanation...\n")
    
    generator = CodeGenerator()
    result = generator.explain_code(code)
    
    print("-" * 60)
    print(result)
    print("-" * 60)
    print("\n[SUCCESS] Explanation complete!")
    print("\nPress Enter to continue...")
    input()


def refactor_code_demo():
    """
    Demo for code refactoring
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("="*60)
    print("CODE REFACTORING")
    print("="*60)
    
    code = get_multiline_input("Paste the code you want to refactor:")
    
    if not code.strip():
        print("\n[ERROR] No code provided. Returning to menu...")
        time.sleep(2)
        return

    print("\n" + "="*60)
    print("REFACTORING CODE...")
    print("="*60)
    print("\nPlease wait, AI is refactoring your code...\n")
    
    generator = CodeGenerator()
    result = generator.refactor_code(code)
    
    print("-" * 60)
    print(result)
    print("-" * 60)
    print("\n[SUCCESS] Refactoring complete!")
    print("\nPress Enter to continue...")
    input()


def coding_agent_demo_ui():
    """
    Main demo UI function
    """
    print_banner()
    
    # Validate environment
    if not validate_env():
        print("\n[WARNING] Please configure your API keys in the .env file before using the agent.")
        print("          The agent will run in demo mode with limited functionality.\n")
    else:
        model = get_env_var('DEFAULT_MODEL', 'gemini-pro')
        key = get_env_var('GEMINI_API_KEY', '')
        masked_key = f"{key[:5]}...{key[-5:]}" if key else "None"
        print(f"\n[INFO] Active Model: {model}")
        print(f"[INFO] API Key:      {masked_key}\n")
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print_banner()
        print_menu()
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                generate_code_demo()
            elif choice == '2':
                debug_code_demo()
            elif choice == '3':
                explain_code_demo()
            elif choice == '4':
                refactor_code_demo()
            elif choice == '5':
                show_settings()
            elif choice == '6':
                print("\nThank you for using Coding Agent! Goodbye!\n")
                break
            else:
                print("\n[ERROR] Invalid choice. Please enter a number between 1 and 6.\n")
        
        except KeyboardInterrupt:
            print("\n\nInterrupted by user. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n[ERROR] An error occurred: {e}\n")


if __name__ == "__main__":
    coding_agent_demo_ui()
