class student :
    def __init__ (self,name) :
        self.name = name
        self.__marks = 90

student1 = student("Soniya")
print(student1.name)

class Bankaccount :
    def __init__(self) :
        self._balance = 1000

    def show_balance(self) :
        print(self._balance)

account1 = Bankaccount()
account1.show_balance()

class mobile :
    def __init__(self) :
        self._password ="1234"

    def show_password(self) :
        print(self._password)

mobile1 = mobile()
mobile1.show_password()


