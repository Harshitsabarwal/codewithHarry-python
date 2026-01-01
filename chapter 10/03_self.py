class Employee:
    language = "py"# this is a class attribute
    salary = 12000

    def getInfo(self):
    print(f"The language is {self.language}. The salary is {self.salary}")

harsh = Employee()
harsh.language = "java"# this is an instent attribute
harsh.getInfo()