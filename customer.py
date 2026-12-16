class Customer:
    def __init__(self, name: str, national_id: str):
        self.name = name
        self.national_id = national_id
        self.accounts = []

    def __str__(self):
        return f"{self.name} ({self.national_id})"