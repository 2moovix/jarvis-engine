import os


def open_notepad():
    os.system("notepad")
    return "Notepad ouvert"


def register():
    return {
        "open notepad": open_notepad,
        "notepad": open_notepad
    }
