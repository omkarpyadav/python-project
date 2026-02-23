class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)


class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)     # call Person constructor
        self.salary = salary

    def show_salary(self):
        print("Salary:", self.salary)


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)   # call Employee constructor
        self.language = language

    def show_language(self):
        print("Programming Language:", self.language)


# Object creation
dev1 = Developer("Omkar", 80000, "Python")

# Method calls
dev1.show_name()
dev1.show_salary()
dev1.show_language()