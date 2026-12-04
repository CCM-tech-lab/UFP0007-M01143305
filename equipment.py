import datetime



class Equipment:
    def __init__(self, item_id, name):
        self.__id = item_id          
        self.__name = name
        self.__borrower = ""
        self.__loan_date = None

    def get_borrower(self):
        return self.__borrower

    def lend(self, student_name):
        if student_name == "" or self.__borrower != "":
            return False
        self.__borrower = student_name
        self.__loan_date = datetime.date.today()
        return True

    def returned(self):
        self.__borrower = ""
        self.__loan_date = None

    def days_allowed(self):
        return 7

    def show_info(self):
        if self.__borrower == "":
            status = "Free"
        else:
            status = "Borrowed by " + self.__borrower + "on" + str(self.__loan_date)
        return self.__id + " - " + self.__name + " - " + str(self.days_allowed()) + " days - " + status

        if self.is_overdue():
                status = status + " - Loan is OVERDUE"

    def set_name(self, new_name):
        if new_name == '':
            return False
        self.__name = new_name
        return True

    def is_overdue(self):
        if self.__loan_date is None:
            return False
        return (datetime.date.today() - self.__loan_date).days > self.days_allowed()

class Laptop(Equipment):
    def days_allowed(self):
        return 5


class ArduinoKit(Equipment):
    def days_allowed(self):
        return 10
