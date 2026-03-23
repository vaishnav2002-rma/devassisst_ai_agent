from agent.llm import call_llm

def generate_docs(code: str) -> str:
    prompt = f"Generate proper Python docstrings for this code:\n\n{code}"
    return call_llm(prompt)