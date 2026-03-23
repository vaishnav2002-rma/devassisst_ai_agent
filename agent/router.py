def route_task(user_input: str) -> str:
    user_input = user_input.lower()

    if "error" in user_input or "fix" in user_input:
        return "debug"
    elif "document" in user_input or "docstring" in user_input:
        return "doc"
    elif "test" in user_input:
        return "test"
    else:
        return "explain"