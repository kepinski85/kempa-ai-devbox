from core.orchestrator import run_session

if __name__ == "__main__":
    goal = input("What do you want to learn/build? \n> ")

    result = run_session(goal)

    print("\n=== AI TEAM RESPONSE ===\n")
    print(result)