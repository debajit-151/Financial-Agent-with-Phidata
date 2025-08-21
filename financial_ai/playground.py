from financial_agent import financial_agent

def main():
    print("💹 Financial AI Agent is ready!\n")
    print("Type your financial queries (e.g., 'Analyze Tesla stock performance').")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting Financial Agent. Goodbye 👋")
            break

        # Get response from agent
        response = financial_agent.run(user_input)
        print(f"\nAgent: {response}\n")

if __name__ == "__main__":
    main()
