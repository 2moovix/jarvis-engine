from brain.brain_engine import BrainEngine
from action_engine import ActionEngine


class Jarvis:

    def __init__(self):
        self.brain = BrainEngine()
        self.action = ActionEngine()

    def run(self, text: str):

        print("\n🧠 INPUT:", text)

        brain = self.brain.think(text)

        print("\n🧠 BRAIN:", brain)

        result = self.action.execute(brain)

        print("\n⚡ RESULT:", result)

        return result


if __name__ == "__main__":

    j = Jarvis()

    print("🚀 Jarvis V1 started")

    while True:
        msg = input("\nJarvis > ")
        j.run(msg)