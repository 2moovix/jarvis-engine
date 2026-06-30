import os


class FileEditor:

    def __init__(self):
        pass

    def read(self, path):

        if not os.path.exists(path):
            return None

        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    def write(self, path, content):

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

        return True

    def replace(self, path, old, new):

        text = self.read(path)

        if text is None:
            return False

        text = text.replace(old, new)

        self.write(path, text)

        return True