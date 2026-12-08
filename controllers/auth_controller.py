from services.auth_service import AuthService

class AuthController:

    def __init__(self):
        self.auth_service=AuthService()

    def register(self,full_name,email,password):
        result=self.auth_service.register(full_name,email,password)
        return result

    def login(self,email,password):
        result=self.auth_service.login(email,password)
        return result