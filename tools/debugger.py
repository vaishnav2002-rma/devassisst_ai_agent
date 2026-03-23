from agent.llm import call_llm

def debug_code(code: str) -> str:
    prompt = f"""
    The following code has an error. Identify the issue and fix it:

    {code}

    Provide:
    1. Error explanation
    2. Fixed code
    """
    return call_llm(prompt)