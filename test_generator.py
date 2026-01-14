"""
Quick test of the AI generator
"""
from ai_generator import CodeGenerator

# Test the generator
generator = CodeGenerator()

print("Testing AI Code Generator...")
print("="*60)

# Test with a simple prompt
prompt = "create a function that draws emoji"
print(f"\nPrompt: {prompt}\n")

code = generator.generate_code(prompt)

print("Generated Code:")
print("-"*60)
print(code)
print("-"*60)

# Save to file
with open("test_output.py", 'w', encoding='utf-8') as f:
    f.write(code)

print("\n[SUCCESS] Code saved to test_output.py")
