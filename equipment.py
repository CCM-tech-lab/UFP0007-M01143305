import datetime


class Equipment:
    def __init__(self, item_id, name):
        self.__id = item_id
        self.__name = name
        self.__borrower = ""
        self.__loan_date = None

    # getters: let other files read the private details
    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_borrower(self):
        return self.__borrower

    def get_loan_date(self):
        return self.__loan_date

    def get_type(self):
        return ''

    # lends the item if it is free and a name was given
    # loan_date is optional: no date given means use today
    def lend(self, student_name, loan_date=None):
        if student_name == "" or self.__borrower != "":
            return False
        self.__borrower = student_name
        if loan_date is None:
            loan_date = datetime.date.today()
        self.__loan_date = loan_date
        return True

    # takes the item back and clears the loan date
    def returned(self):
        self.__borrower = ""
        self.__loan_date = None

    # default loan period, child classes replace this with their own number
    def days_allowed(self):
        return 7

    # builds one line describing the item
    def show_info(self):
        if self.__borrower == "":
            status = "Free"
        else:
            status = "Borrowed by " + self.__borrower + " on " + str(self.__loan_date)
            if self.is_overdue():
                status = status + " - OVERDUE"
        return self.__id + " - " + self.__name + " - " + str(self.days_allowed()) + " days - " + status

    # changes the name, but refuses an empty one
    def set_name(self, new_name):
        if new_name == '':
            return False
        self.__name = new_name
        return True

    # True if it has been out for longer than the days allowed
    def is_overdue(self):
        if self.__loan_date is None:
            return False
        return (datetime.date.today() - self.__loan_date).days > self.days_allowed()


class Laptop(Equipment):
    def get_type(self):
        return 'l'

    def days_allowed(self):
        return 5


class ArduinoKit(Equipment):
    def get_type(self):
        return 'k'

    def days_allowed(self):
        return 10
