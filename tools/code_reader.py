from agent.llm import call_llm

def explain_code(code: str) -> str:
    prompt = f"Explain the following code clearly:\n\n{code}"
    return call_llm(prompt)