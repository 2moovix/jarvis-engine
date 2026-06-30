from editor.file_editor import FileEditor


class PatchApplier:

    def __init__(self):

        self.editor = FileEditor()

    def apply(self, patch: dict):

        if patch["action"] != "replace":
            return False

        path = patch["file"]

        for change in patch["changes"]:

            success = self.editor.replace(
                path,
                change["old"],
                change["new"]
            )

            if not success:
                return False

        return True