from repositories.transaction_repository import TransactionRepository

class TransactionService:

    def __init__(self):

        self.transaction_repository=TransactionRepository()

    def get_recent_transactions(self,user_id):

        transactions=self.transaction_repository.get_recent_transactions(user_id)

        return transactions

    def get_all_transactions(self,user_id):

        transactions=self.transaction_repository.get_all_transactions(user_id)

        return transactions

    def get_transactions_by_date(self,user_id,start_date,end_date):

        transactions=self.transaction_repository.get_transactions_by_date(
            user_id,
            start_date,
            end_date
        )

        return transactions
    def get_transaction_summary(self,user_id):

        summary=self.transaction_repository.get_transaction_summary(user_id)

        return summary

    def add_transaction(self,user_id,category_id,payment_id,amount,transaction_type,description,transaction_date):

        transaction_id=self.transaction_repository.add_transaction(
            user_id,
            category_id,
            payment_id,
            amount,
            transaction_type,
            description,
            transaction_date
        )

        return transaction_id


    def update_transaction(self,transaction_id,user_id,category_id,payment_id,amount,transaction_type,description,transaction_date):

        result=self.transaction_repository.update_transaction(
            transaction_id,
            user_id,
            category_id,
            payment_id,
            amount,
            transaction_type,
            description,
            transaction_date
        )

        return result

    def delete_transaction(self,transaction_id,user_id):

        result=self.transaction_repository.delete_transaction(
            transaction_id,
            user_id
        )

        return result

    def get_user_categories(self,user_id,transaction_type):

        categories=self.transaction_repository.get_user_categories(user_id,transaction_type)

        return categories


    def get_user_payment_methods(self,user_id):

        payment_methods=self.transaction_repository.get_user_payment_methods(user_id)

        return payment_methods