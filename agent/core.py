from config.settings import client, MODEL_NAME
from agent.router import route_task
from tools.code_reader import explain_code
from tools.debugger import debug_code
from tools.doc_generator import generate_docs
from tools.test_generator import generate_tests


def run_agent(user_input: str) -> str:
    task = route_task(user_input)

    if task == "debug":
        return debug_code(user_input)
    elif task == "doc":
        return generate_docs(user_input)
    elif task == "test":
        return generate_tests(user_input)
    else:
        return explain_code(user_input)