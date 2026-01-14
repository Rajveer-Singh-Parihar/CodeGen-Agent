"""
AI Code Generator using Google Gemini API
"""
import os
import google.generativeai as genai
from helper import get_env_var


class CodeGenerator:
    """
    AI-powered code generator using Google Gemini
    """
    
    def __init__(self):
        """Initialize the code generator with Gemini API"""
        self.api_key = get_env_var('GEMINI_API_KEY')
        self.model_name = get_env_var('DEFAULT_MODEL', 'gemini-pro')
        self.temperature = float(get_env_var('TEMPERATURE', '0.7'))
        
        if self.api_key and self.api_key != 'your_gemini_api_key_here':
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(self.model_name)
            self.is_configured = True
        else:
            self.model = None
            self.is_configured = False
    
    def generate_code(self, prompt):
        """
        Generate code based on user prompt
        
        Args:
            prompt (str): User's description of what code to generate
            
        Returns:
            str: Generated code or error message
        """
        if not self.is_configured:
            print("\n[WARNING] API Key not configured. Using demo mode.")
            return self._get_demo_code(prompt)
        
        try:
            # Create a detailed prompt for code generation
            full_prompt = f"""You are an expert Python programmer. Generate clean, well-documented Python code based on the following request:

{prompt}

Requirements:
1. Include proper docstrings
2. Add type hints where appropriate
3. Include example usage in if __name__ == "__main__" block
4. Add comments for complex logic
5. Follow PEP 8 style guidelines
6. Make the code production-ready

Generate ONLY the Python code, no explanations before or after."""

            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.temperature,
                )
            )
            
            # Extract code from response
            code = response.text.strip()
            
            # Remove markdown code blocks if present
            if code.startswith('```python'):
                code = code[9:]  # Remove ```python
            elif code.startswith('```'):
                code = code[3:]  # Remove ```
            
            if code.endswith('```'):
                code = code[:-3]  # Remove trailing ```
            
            return code.strip()
            
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg:
                return "# Error: Quota Exceeded. Please wait a moment or check your API plan.\n# You can try changing the model in .env to 'gemini-flash-latest'."
            return f"# Error generating code: {error_msg}\n# Please check your API key and try again."
    
    def _get_demo_code(self, prompt):
        """
        Return demo code when API is not configured
        """
        return f'''# Demo Mode - API Key Not Configured
# Your request: {prompt}

def example_function():
    """
    This is a demo function.
    Configure your GEMINI_API_KEY in .env to get real AI-generated code.
    """
    print("Hello from the Coding Agent!")
    print("Please configure your Gemini API key to use AI code generation.")
    
    # Example: Simple demonstration
    for i in range(5):
        print(f"Demo iteration {{i + 1}}")


if __name__ == "__main__":
    example_function()
'''

    def debug_code(self, code):
        """
        Analyze code for potential issues
        
        Args:
            code (str): Code to analyze
            
        Returns:
            str: Analysis results
        """
        if not self.is_configured:
            return "API key not configured. Please set GEMINI_API_KEY in .env file."
        
        try:
            prompt = f"""Analyze the following Python code for potential issues, bugs, and improvements:

```python
{code}
```

Provide:
1. List of potential bugs or issues
2. Code quality suggestions
3. Performance improvements
4. Security concerns (if any)

Format your response as a clear, numbered list."""

            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            return f"Error analyzing code: {str(e)}"
    
    def explain_code(self, code):
        """
        Explain what a piece of code does
        
        Args:
            code (str): Code to explain
            
        Returns:
            str: Explanation
        """
        if not self.is_configured:
            return "API key not configured. Please set GEMINI_API_KEY in .env file."
        
        try:
            prompt = f"""Explain the following Python code in simple terms:

```python
{code}
```

Provide:
1. What the code does (high-level overview)
2. Step-by-step breakdown of key parts
3. Any important concepts or patterns used

Make it easy to understand for someone learning Python."""

            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            return f"Error explaining code: {str(e)}"
    
    def refactor_code(self, code):
        """
        Suggest refactoring improvements
        
        Args:
            code (str): Code to refactor
            
        Returns:
            str: Refactored code with explanations
        """
        if not self.is_configured:
            return "API key not configured. Please set GEMINI_API_KEY in .env file."
        
        try:
            prompt = f"""Refactor the following Python code to improve its quality:

```python
{code}
```

Provide:
1. The refactored code
2. Explanation of what was improved
3. Why these changes make the code better

Focus on: readability, maintainability, performance, and following best practices."""

            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            return f"Error refactoring code: {str(e)}"
