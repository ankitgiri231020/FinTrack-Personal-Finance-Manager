from config.database import get_connection
class UserRepository:
    def register_user(self,user):

            conn=get_connection()
            cursor=conn.cursor()

            try:

                # New user insert karna
                query="""
                INSERT INTO users (full_name,email,password)
                VALUES (%s,%s,%s)
                """

                values=(user.full_name,user.email,user.password)

                cursor.execute(query,values)

                user_id=cursor.lastrowid

                # Default categories
                categories=[
                    (user_id,"Salary","income"),
                    (user_id,"Freelance","income"),
                    (user_id,"Business","income"),
                    (user_id,"Other Income","income"),
                    (user_id,"Food","expense"),
                    (user_id,"Travel","expense"),
                    (user_id,"Shopping","expense"),
                    (user_id,"Bills","expense"),
                    (user_id,"Health","expense"),
                    (user_id,"Education","expense"),
                    (user_id,"Entertainment","expense"),
                    (user_id,"Other Expense","expense")
                ]

                cursor.executemany(
                    """
                    INSERT INTO categories
                    (user_id,category_name,category_type)
                    VALUES (%s,%s,%s)
                    """,
                    categories
                )

                # Default payment methods
                payment_methods=[
                    (user_id,"Cash"),
                    (user_id,"UPI"),
                    (user_id,"Debit Card"),
                    (user_id,"Credit Card"),
                    (user_id,"Net Banking")
                ]

                cursor.executemany(
                    """
                    INSERT INTO payment_methods
                    (user_id,method_name)
                    VALUES (%s,%s)
                    """,
                    payment_methods
                )

                conn.commit()

                return user_id

            except Exception:

                conn.rollback()
                raise

            finally:

                cursor.close()
                conn.close()
    
    def get_user_by_email(self,email):

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        query="SELECT * FROM users WHERE email=%s"

        cursor.execute(query,(email,))

        user=cursor.fetchone()

        cursor.close()
        conn.close()

        return user