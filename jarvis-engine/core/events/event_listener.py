from datetime import datetime


class EventListener:
    """
    Central listener system for Jarvis OS.

    Receives events from EventBus and
    distributes them to UI / Voice / Logs.
    """


    def __init__(self):

        self.events = []

        self.ui_callback = None

        self.voice_callback = None



    # =====================================================
    # ATTACH UI
    # =====================================================

    def attach_ui(self, callback):

        self.ui_callback = callback



    # =====================================================
    # ATTACH VOICE
    # =====================================================

    def attach_voice(self, callback):

        self.voice_callback = callback



    # =====================================================
    # RECEIVE EVENT
    # =====================================================

    def handle(self, data=None):

        event = {

            "timestamp":
                datetime.now().isoformat(),

            "data":
                data

        }


        self.events.append(event)



        # UI OUTPUT

        if self.ui_callback:

            try:

                self.ui_callback(
                    data
                )

            except Exception as e:

                print(
                    "UI listener error:",
                    e
                )



        # VOICE OUTPUT

        if self.voice_callback:

            try:

                self.voice_callback(
                    data
                )

            except Exception as e:

                print(
                    "Voice listener error:",
                    e
                )



    # =====================================================
    # HISTORY
    # =====================================================

    def get_history(self):

        return self.events