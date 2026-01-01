class Employee:
    language = "py"# this is a class attribute
    salary = 12000

    def __init__(self): #dunder methid which is automatically called
        print("I am creating an object")

    def getInfo(self):
    print(f"The language is {self.language}. The salary is {self.salary}")

harsh = Employee()
harsh.language = "java"# this is an instent attribute
print(harsh.language,harsh.salary)

rohan = Employee()