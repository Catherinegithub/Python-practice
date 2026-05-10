class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f'name:',self.name)
        print(f'age',self.age)

class Employee(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary=salary
    def display_salary(self):
        print(f'salary',self.salary)

class Manager(Employee):
    def __init__(self,name,age,salary,department):
        super().__init__(name,age,salary)
        self.department=department
    def display_department(self):
        print(f'department',self.department)

m = Manager(
    department="Engineering",
    salary=90000,
    name="Catherine",
    age=30
)

m.display()
m.display_salary()
m.display_department()
