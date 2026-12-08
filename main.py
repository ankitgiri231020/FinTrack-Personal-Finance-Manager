# from config.database import get_connection
# conn = get_connection()
# if conn.is_connected():
#     print("Connected to the database")
# conn.close()

# from controllers.auth_controller import AuthController

# auth=AuthController()

# # Registration Test
# result=auth.register(
#     "Ankit",
#     "ankit@test.com",
#     "ankit12345"
# )

# print("Registration:",result)

# # Login Test
# result=auth.login(
#     "ankit@test.com",
#     "ankit12345"
# )

# print("Login:",result)

from views.login_view import LoginView

app=LoginView()
