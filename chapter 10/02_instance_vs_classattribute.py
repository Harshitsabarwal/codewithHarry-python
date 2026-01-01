class Employee:
    language = "python"# this is a class attribute
    salary = 12000

harsh = Employee()
harsh.language = "java"# this is an object attribute
print(harsh.language, harsh.salary)