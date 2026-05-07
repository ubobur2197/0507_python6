class BankAccount:
    def __init__(self, account_number, account_name, balance=0):
        self.__account_number = account_number
        self.__account_name = account_name
        self.__balance = balance

    def get_account_number(self):
        return self.__account_number

    def get_account_name(self):
        return self.__account_name

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Depozit miqdori 0 dan katta bo'lishi kerak")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
        elif amount <= 0:
            print("Cheklangan miqdor 0 dan katta bo'lishi kerak")
        else:
            print("Hisobingizda yetarli mablag' yo'q")

    def transfer(self, amount, to_account):
        if amount > 0 and amount <= self.__balance:
            self.withdraw(amount)
            to_account.deposit(amount)
        elif amount <= 0:
            print("Ko'chiriladigan miqdor 0 dan katta bo'lishi kerak")
        else:
            print("Hisobingizda yetarli mablag' yo'q")


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, account_name, balance=0):
        if account_number not in self.accounts:
            self.accounts[account_number] = BankAccount(account_number, account_name, balance)
        else:
            print("Bunday hisob raqami mavjud")

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def list_accounts(self):
        for account_number, account in self.accounts.items():
            print(f"Hisob raqami: {account.get_account_number()}, Hisob egasi: {account.get_account_name()}, Balans: {account.get_balance()}")


def main():
    bank = Bank()
    bank.create_account("1234567890", "John Doe", 1000)
    bank.create_account("9876543210", "Jane Doe", 500)
    print("Hisoblar ro'yxati:")
    bank.list_accounts()
    account1 = bank.get_account("1234567890")
    account2 = bank.get_account("9876543210")
    account1.transfer(200, account2)
    print("Hisoblar ro'yxati (transferdan keyin):")
    bank.list_accounts()


if __name__ == "__main__":
    main()