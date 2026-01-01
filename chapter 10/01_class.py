class Employee:
    language = "py"# this is a class attribute
    salary = 12000

harsh = Employee()
harsh.name = "Harsh"# this is an object attribute
print(harsh.name,harsh.language, harsh.salary)