import time


class LiveSystemV1:

    def __init__(self, loop=None, instagram_bridge=None):

        self.loop = loop
        self.instagram = instagram_bridge

        self.running = False
        self.iteration = 0

    def start(self, initial_task=None):

        print("\n⚡ LIVE SYSTEM V1 STARTED")

        self.running = True
        task = initial_task or {"task": "boot"}

        while self.running:

            self.iteration += 1

            print(f"\n🧠 CYCLE #{self.iteration}")

            # -----------------------------
            # INSTAGRAM
            # -----------------------------
            if self.instagram:
                try:
                    result = self.instagram.sync()
                    print("📥 Instagram:", result.get("count", 0))
                except Exception as e:
                    print("Instagram error:", e)

            # -----------------------------
            # LOOP
            # -----------------------------
            if self.loop:
                try:
                    if hasattr(self.loop, "start"):
                        self.loop.start(initial_task=task)
                except Exception as e:
                    print("Loop error:", e)

            time.sleep(5)

    def stop(self):
        print("\n🛑 LIVE SYSTEM STOPPED")
        self.running = False