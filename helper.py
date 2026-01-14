"""
Helper utilities for the Coding Agent
"""
import os
from pathlib import Path
from dotenv import load_dotenv


def load_env():
    """
    Load environment variables from .env file
    """
    # Get the directory where this script is located
    current_dir = Path(__file__).parent
    env_path = current_dir / '.env'
    
    # Load the .env file if it exists
    if env_path.exists():
        load_dotenv(env_path)
        # Silently load - no message needed
    else:
        print(f"[WARNING] .env file not found at {env_path}")
        print("          Creating a template .env file...")
        create_env_template(env_path)
    
    return True


def create_env_template(env_path):
    """
    Create a template .env file with placeholder values
    """
    template = """# Coding Agent Environment Configuration

# API Keys (add your actual keys here)
GEMINI_API_KEY=your_gemini_api_key_here

# Model Configuration
DEFAULT_MODEL=gemini-pro
TEMPERATURE=0.7
MAX_TOKENS=2000

# Agent Settings
AGENT_NAME=CodingAgent
VERBOSE=true
"""
    
    with open(env_path, 'w') as f:
        f.write(template)
    
    print(f"[OK] Created template .env file at {env_path}")
    print("     Please update it with your actual API keys")


def get_env_var(key, default=None):
    """
    Get an environment variable with optional default value
    """
    return os.getenv(key, default)


def validate_env():
    """
    Validate that required environment variables are set
    """
    gemini_key = os.getenv('GEMINI_API_KEY')
    
    if not gemini_key or gemini_key == 'your_gemini_api_key_here':
        print(f"[WARNING] Missing or placeholder value for GEMINI_API_KEY")
        return False
    
    return True
