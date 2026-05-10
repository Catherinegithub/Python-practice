class Person:
    def __init__(self,name,age,*args,**kwargs):
        self.name=name
        self.age=age
    def display_info(self):
        print(f'name:{self.name}')
        print(f'age :{self.age}')

class Employee(Person):
    def __init__(self,name,age,salary,*args,**kwargs):
        super().__init__(name,age,*args,**kwargs)
        self.salary=salary
    def display_info(self):
        super().display_info()
        print(f'salary {self.salary}')

class Manager(Employee):
    def __init__(self,name,age,salary,department,team_size,*args,**kwargs):
        super().__init__(name,age,salary,*args,**kwargs)
        self.department=department
        self.teamsize=team_size
    def display_info(self):
        super().display_info()
        print(f'department {self.department}')
        print(f'teamsize {self.teamsize}')

m = Manager(
    name="Catherine",
    age=30,
    salary=90000,
    department="Engineering",
    team_size=12
)

m.display_info()

