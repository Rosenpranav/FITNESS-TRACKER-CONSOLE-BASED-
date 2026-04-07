class User:
    def __init__(self, user_id, name, age, email):
        self.user_id = user_id
        self.name = name
        self.age = age
        self.email = email
        self.activities = []
        self.goals = []

    def __str__(self):
        return f'User({self.name}, Age: {self.age}, Email: {self.email})'
