from abc import ABC, abstractmethod
from entidades.user import User

class UserRepository(ABC):

    @abstractmethod
    def save(self, user: User):
        pass

    @abstractmethod
    def get_all(self):
        pass
