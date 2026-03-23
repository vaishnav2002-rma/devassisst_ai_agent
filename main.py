from agent.core import run_agent

def main():
    print("DevAssist AI Agent (Gemini Powered)")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("Enter code or query:\n")

        if user_input.lower() == "exit":
            break

        response = run_agent(user_input)

        print("\n--- AI Response ---\n")
        print(response)
        print("\n-------------------\n")

if __name__ == "__main__":
    main()