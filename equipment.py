class Equipment:
    def __init__(self, item_id, name):
        self.__id = item_id          
        self.__name = name
        self.__borrower = ""         

    def get_borrower(self):
        return self.__borrower

    def lend(self, student_name):
        if student_name == "" or self.__borrower != "":
            return False
        self.__borrower = student_name
        return True

    def returned(self):
        self.__borrower = ""

    def days_allowed(self):
        return 7

    def show_info(self):
        if self.__borrower == "":
            status = "Free"
        else:
            status = "Borrowed by " + self.__borrower
        return self.__id + " - " + self.__name + " - " + str(self.days_allowed()) + " days - " + status

    def set_name(self, new_name):
        if new_name == '':
            return False
        self.__name = new_name
        return True

class Laptop(Equipment):
    def days_allowed(self):
        return 5


class ArduinoKit(Equipment):
    def days_allowed(self):
        return 10
