from entidades.user import User
from interfaces.user_repository import UserRepository

class CreateUserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, user_id: int, name: str):
        user = User(user_id, name)
        self.repository.save(user)
