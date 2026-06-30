"""
==================================================
JARVIS TEST FILE
==================================================
Ce fichier sert uniquement à tester les capacités
du FileEditor, du PatchEngine et du GitHub Write
Engine.
==================================================
"""


class LoginSystem:

    def __init__(self):
        self.token = None
        self.user = None

    def login(self, token):

        # Code volontairement imparfait
        if token is None:
            return False

        self.token = token
        return True

    def logout(self):

        self.token = None

    def is_logged(self):

        if self.token is None:
            return False

        return True


class User:

    def __init__(self, username):

        self.username = username

    def display(self):

        print("Utilisateur :", self.username)


def say_Jarvis():

    print("Jarvis")


def main():

    user = User("Thomas")

    user.display()

    login = LoginSystem()

    print(login.login("abc123"))

    say_Jarvis()


if __name__ == "__main__":
    main()