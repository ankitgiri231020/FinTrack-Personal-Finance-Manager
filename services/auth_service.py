from models.user import User
import bcrypt
from repositories.user_repository import UserRepository


class AuthService:

    def __init__(self):
        self.user_repository=UserRepository()

    def register(self,full_name,email,password):

        if not full_name or not email or not password:
            return False,"All fields are required!"

        existing_user=self.user_repository.get_user_by_email(email)

        if existing_user:
            return False,"Email already registered!"

        password_bytes=password.encode('utf-8')

        hashed_password=bcrypt.hashpw(
            password_bytes,
            bcrypt.gensalt()
        )

        user=User(full_name,email,hashed_password.decode('utf-8'))

        user_id=self.user_repository.register_user(user)
    
        return True,"Registration successful!"

    def login(self,email,password):

        if not email or not password:
            return False,"Email and password are required!",None

        user=self.user_repository.get_user_by_email(email)

        if not user:
            return False,"Invalid email or password!",None

        entered_password=password.encode('utf-8')
        stored_password=user["password"].encode('utf-8')

        if bcrypt.checkpw(entered_password,stored_password):
            return True,"Login successful!",user

        return False,"Invalid email or password!",None