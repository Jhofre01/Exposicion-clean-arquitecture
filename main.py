from infraestructura.user_repository_impl import UserRepositoryImpl
from casosdeuso.create_user import CreateUserUseCase
from controlador.user_controller import UserController

repository = UserRepositoryImpl()
use_case = CreateUserUseCase(repository)
controller = UserController(use_case)

controller.create_user(1, "Juan")
controller.create_user(2, "María")

for user in repository.get_all():
    print(f"ID: {user.user_id}, Nombre: {user.name}")
