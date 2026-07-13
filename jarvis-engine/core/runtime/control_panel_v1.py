class ControlPanelV1:

    def __init__(self, live_system=None, instagram_bridge=None, loop=None):

        self.live = live_system
        self.instagram = instagram_bridge
        self.loop = loop

        self.running = False

    def start(self):

        print("\n🧠 JARVIS CONTROL PANEL V1")
        print("Commands: start | stop | status | instagram | loop | exit")

        self.running = True

        while self.running:

            cmd = input("\nJARVIS > ").strip().lower()

            # START LIVE
            if cmd == "start":
                print("⚡ Starting Live System...")

                if self.live:
                    self.live.start()

            # STOP LIVE
            elif cmd == "stop":
                print("🛑 Stopping Live System...")

                if self.live:
                    self.live.stop()

            # STATUS
            elif cmd == "status":
                print("\n📊 STATUS")
                print("Live:", bool(self.live))
                print("Instagram:", bool(self.instagram))
                print("Loop:", bool(self.loop))

            # INSTAGRAM SYNC
            elif cmd == "instagram":
                print("📥 Instagram sync...")

                if self.instagram:
                    self.instagram.sync()

            # ONE LOOP CYCLE
            elif cmd == "loop":
                print("🔁 Manual loop cycle")

                if self.loop and hasattr(self.loop, "start"):
                    self.loop.start({"task": "manual"})

            # EXIT
            elif cmd == "exit":
                print("👋 Bye")
                self.running = False

            else:
                print("❌ Unknown command")