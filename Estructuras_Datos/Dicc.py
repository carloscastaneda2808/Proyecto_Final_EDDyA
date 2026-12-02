class Dicc:
    def __init__(self, key, value):
        self.key = str(key)
        self.value = value

    def str_complete(self):
        return f"{self.key} : {self.value}"

    def __str__(self):
        return self.key