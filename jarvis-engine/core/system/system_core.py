from datetime import datetime
import traceback


class SystemCore:

    def __init__(self):

        print("🧠 Initializing Jarvis System Core...")

        # =====================================================
        # MODULE REGISTRY
        # =====================================================
        self.modules = {}

        # =====================================================
        # SYSTEM STATE
        # =====================================================
        self.running = False
        self.started_at = None

        # =====================================================
        # SYSTEM INFORMATION
        # =====================================================
        self.version = "1.0"
        self.name = "Jarvis System Core"

    # =====================================================
    # REGISTER MODULE
    # =====================================================
    def register(self, name, module):

        self.modules[name] = module

        print(f"✅ Registered module : {name}")

    # =====================================================
    # UNREGISTER MODULE
    # =====================================================
    def unregister(self, name):

        if name in self.modules:

            del self.modules[name]

            print(f"🗑 Removed module : {name}")

    # =====================================================
    # GET MODULE
    # =====================================================
    def get(self, name):

        return self.modules.get(name)

    # =====================================================
    # LIST MODULES
    # =====================================================
    def list_modules(self):

        return list(self.modules.keys())

    # =====================================================
    # START SYSTEM
    # =====================================================
    def start(self):

        print("\n🚀 STARTING JARVIS SYSTEM CORE")

        self.running = True
        self.started_at = datetime.now()

        print(f"📦 Modules detected : {len(self.modules)}")

        self.boot_modules()

        print("\n✅ SYSTEM CORE READY")

    # =====================================================
    # BOOT ALL MODULES
    # =====================================================
    def boot_modules(self):

        print("\n🔄 Boot sequence")

        for name, module in self.modules.items():

            try:

                if hasattr(module, "connect"):
                    module.connect()

                elif hasattr(module, "start"):
                    module.start()

                print(f"   ✅ {name}")

            except Exception as e:

                print(f"   ❌ {name} : {e}")

    # =====================================================
    # STOP SYSTEM
    # =====================================================
    def stop(self):

        print("\n🛑 Stopping Jarvis...")

        self.running = False

    # =====================================================
    # EXECUTE MODULE METHOD
    # =====================================================
    def execute(self,
                module_name,
                method_name,
                *args,
                **kwargs):

        module = self.get(module_name)

        if module is None:

            raise Exception(f"Unknown module : {module_name}")

        if not hasattr(module, method_name):

            raise Exception(
                f"{module_name} has no method '{method_name}'"
            )

        method = getattr(module, method_name)

        return method(*args, **kwargs)

    # =====================================================
    # HEALTH CHECK
    # =====================================================
    def health_check(self):

        report = {}

        for name, module in self.modules.items():

            try:

                if hasattr(module, "status"):

                    report[name] = module.status()

                else:

                    report[name] = {
                        "status": "unknown"
                    }

            except Exception as e:

                report[name] = {
                    "status": "error",
                    "error": str(e)
                }

        return report

    # =====================================================
    # SYSTEM STATUS
    # =====================================================
    def status(self):

        return {

            "system": self.name,

            "version": self.version,

            "running": self.running,

            "started_at": self.started_at,

            "module_count": len(self.modules),

            "modules": self.list_modules()

        }

    # =====================================================
    # SYSTEM SUMMARY
    # =====================================================
    def summary(self):

        print("\n==============================")

        print("🧠 JARVIS SYSTEM CORE")

        print("==============================")

        print(f"Running : {self.running}")

        print(f"Modules : {len(self.modules)}")

        print()

        for module in self.modules:

            print(f" • {module}")

        print("==============================")

    # =====================================================
    # RESTART
    # =====================================================
    def restart(self):

        print("\n♻ Restarting System Core")

        self.stop()

        self.start()

    # =====================================================
    # SAFE EXECUTION WRAPPER
    # =====================================================
    def safe_execute(self,
                     module_name,
                     method_name,
                     *args,
                     **kwargs):

        try:

            result = self.execute(
                module_name,
                method_name,
                *args,
                **kwargs
            )

            return {

                "status": "success",

                "result": result

            }

        except Exception as e:

            return {

                "status": "failed",

                "error": str(e),

                "trace": traceback.format_exc()

            }