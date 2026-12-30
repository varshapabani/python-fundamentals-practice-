class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def display_info(self):
        print(self.name, self.age)
student1 = student("Varsha", 22)
student2 = student("Aditiya", 28)
student3 = student("Ashish", 18)
        
print(student1.name, student1.age)
print(student2.name, student2.age)
print(student3.name, student3.age)