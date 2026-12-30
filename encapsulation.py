class student:

    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks < 0:
            print("Rejected marks!")
        else:
            self.__marks = marks



s1 = student(85)
print(s1.get_marks())

s1.set_marks(-5)
print(s1.get_marks())