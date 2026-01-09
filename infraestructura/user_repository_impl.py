from interfaces.user_repository import UserRepository

class UserRepositoryImpl(UserRepository):
    def __init__(self):
        self.users = []

    def save(self, user):
        self.users.append(user)

    def get_all(self):
        return self.users
