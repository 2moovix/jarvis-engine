from backend.brain.brain_orchestrator import BrainOrchestrator


def main():

    brain = BrainOrchestrator()

    print("🧠 Jarvis OS démarré (mode CTO)")
    print("Tape 'exit' pour quitter\n")

    while True:

        user_input = input("You > ")

        if user_input.lower() in ["exit", "quit", "stop"]:
            print("Jarvis arrêté.")
            break

        result = brain.process(user_input)

        print("\nJarvis >")
        print(result)
        print("\n" + "-"*50 + "\n")


if __name__ == "__main__":
    main()