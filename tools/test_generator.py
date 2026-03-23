from agent.llm import call_llm

def generate_tests(code: str) -> str:
    prompt = f"Generate pytest unit tests for this code:\n\n{code}"
    return call_llm(prompt)