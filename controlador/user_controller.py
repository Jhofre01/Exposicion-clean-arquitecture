class UserController:
    def __init__(self, create_user_use_case):
        self.create_user_use_case = create_user_use_case

    def create_user(self, user_id, name):
        self.create_user_use_case.execute(user_id, name)
