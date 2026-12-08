from config.database import get_connection

class TransactionRepository:

    def get_recent_transactions(self,user_id):

        conn=get_connection()

        cursor=conn.cursor(dictionary=True)

        query="""
        SELECT
            t.transaction_id,
            t.amount,
            t.transaction_type,
            t.description,
            t.transaction_date,
            c.category_name
        FROM transactions t
        JOIN categories c
        ON t.category_id=c.category_id
        WHERE t.user_id=%s
        ORDER BY t.transaction_date DESC
        LIMIT 5
        """

        cursor.execute(query,(user_id,))

        transactions=cursor.fetchall()

        cursor.close()
        conn.close()

        return transactions

    def get_all_transactions(self,user_id):

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        query="""
        SELECT
            t.transaction_id,
            t.amount,
            t.transaction_type,
            t.description,
            t.transaction_date,
            c.category_name,
            p.method_name
        FROM transactions t

        JOIN categories c
        ON t.category_id=c.category_id

        JOIN payment_methods p
        ON t.payment_id=p.payment_id

        WHERE t.user_id=%s

        ORDER BY t.transaction_date DESC
        """

        cursor.execute(query,(user_id,))

        transactions=cursor.fetchall()

        cursor.close()
        conn.close()

        return transactions


    def get_transactions_by_date(self,user_id,start_date,end_date):

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        query="""
        SELECT
            t.transaction_id,
            t.amount,
            t.transaction_type,
            t.description,
            t.transaction_date,
            c.category_name,
            p.method_name
        FROM transactions t

        JOIN categories c
        ON t.category_id=c.category_id

        JOIN payment_methods p
        ON t.payment_id=p.payment_id

        WHERE t.user_id=%s
        AND t.transaction_date BETWEEN %s AND %s

        ORDER BY t.transaction_date DESC
        """

        cursor.execute(query,(user_id,start_date,end_date))

        transactions=cursor.fetchall()

        cursor.close()
        conn.close()

        return transactions

    def get_transaction_summary(self,user_id):

        conn=get_connection()

        cursor=conn.cursor(dictionary=True)

        query="""
        SELECT

        COALESCE(SUM(
            CASE WHEN transaction_type='income'
            THEN amount ELSE 0 END
        ),0) AS total_income,

        COALESCE(SUM(
            CASE WHEN transaction_type='expense'
            THEN amount ELSE 0 END
        ),0) AS total_expenses,

        COALESCE(SUM(
            CASE WHEN transaction_type='income'
            AND MONTH(transaction_date)=MONTH(CURDATE())
            AND YEAR(transaction_date)=YEAR(CURDATE())
            THEN amount ELSE 0 END
        ),0) AS monthly_income,

        COALESCE(SUM(
            CASE WHEN transaction_type='expense'
            AND MONTH(transaction_date)=MONTH(CURDATE())
            AND YEAR(transaction_date)=YEAR(CURDATE())
            THEN amount ELSE 0 END
        ),0) AS monthly_expenses

        FROM transactions
        WHERE user_id=%s
        """

        cursor.execute(query,(user_id,))

        summary=cursor.fetchone()

        cursor.close()
        conn.close()

        return summary
    
    def add_transaction(self,user_id,category_id,payment_id,amount,transaction_type,description,transaction_date):

        conn=get_connection()
        cursor=conn.cursor()

        query="""
        INSERT INTO transactions
        (user_id,category_id,payment_id,amount,transaction_type,description,transaction_date)
        VALUES(%s,%s,%s,%s,%s,%s,%s)
        """

        values=(
            user_id,
            category_id,
            payment_id,
            amount,
            transaction_type,
            description,
            transaction_date
        )

        cursor.execute(query,values)

        conn.commit()

        transaction_id=cursor.lastrowid

        cursor.close()
        conn.close()

        return transaction_id

    def get_user_categories(self,user_id,transaction_type):

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        query="""
        SELECT category_id,category_name,category_type
        FROM categories
        WHERE user_id=%s AND category_type=%s
        """

        cursor.execute(query,(user_id,transaction_type))

        categories=cursor.fetchall()

        cursor.close()
        conn.close()

        return categories

    def get_user_payment_methods(self,user_id):

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        query="""
        SELECT payment_id,method_name
        FROM payment_methods
        WHERE user_id=%s
        """

        cursor.execute(query,(user_id,))

        payment_methods=cursor.fetchall()

        cursor.close()
        conn.close()

        return payment_methods
    def update_transaction(self,transaction_id,user_id,category_id,payment_id,amount,transaction_type,description,transaction_date):

        conn=get_connection()
        cursor=conn.cursor()

        query="""
        UPDATE transactions
        SET
            category_id=%s,
            payment_id=%s,
            amount=%s,
            transaction_type=%s,
            description=%s,
            transaction_date=%s
        WHERE transaction_id=%s AND user_id=%s
        """

        values=(
            category_id,
            payment_id,
            amount,
            transaction_type,
            description,
            transaction_date,
            transaction_id,
            user_id
        )

        cursor.execute(query,values)

        conn.commit()

        cursor.close()
        conn.close()

        return True

    def delete_transaction(self,transaction_id,user_id):

        conn=get_connection()
        cursor=conn.cursor()

        query="""
        DELETE FROM transactions
        WHERE transaction_id=%s AND user_id=%s
        """

        values=(
            transaction_id,
            user_id
        )

        cursor.execute(query,values)

        conn.commit()

        cursor.close()
        conn.close()

        return True