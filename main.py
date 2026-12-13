
## x=7
## y=9





class Employee:
    """Common base class for all employees"""
    empCount = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {} # dict with task_name:status
        Employee.empCount += 1

    def display_emp_count(self):
        "Displays the number of employees"
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__ (self):
        Employee.empCount -=1


    def update_salary(self, new_salary):
        self.salary = new_salary

## Typical status(es) for tasks in companies
##    New - just created
##    Pending / Asigned - manager asigned it to an employee
##    In progress - employee still working on it
##    Completed /Done - finished succesfully
##    Rejected - just created
##    Deprecated - no longer relevant
##    Blocked - hit a roadblock, can no longer work on it
        
##    def add_task(self, task_name):
##        self.tasks[task_name] = "New"   # needs tasks defined before (in __init__)
##
##    def update_tasks(self, task_name, status):
##        self.tasks[task_name] = status
        
    def modify_task(self, task_name, status="New"):
        self.tasks[task_name]=status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)





class Manager(Employee):
    mgr_count=0
    def __init__ (self,name,salary,task,position,department):
        super().__init__(name,salary)
        #self.name=name
        #self.salary=salary
        self.task=task
        self.position=position
        self.department=department
        Manager.mgr_count+=1


    def __del__ (self):
            Manager.mgr_count -=1

    def display_employee(self):
        print("Nume:",self.name)

    





emp1=Employee("Alin","5000")
man1=Manager("nume","1234","sefeste","sef","toate")
man1.display_employee()
man1.update_salary("4312")
man1.modify_task("sefeste","inceput")
#man1.modify_task("sefeste","sfarsit")
#man1.display_task("sefeste")
emp1.display_employee()

print(emp1.empCount)
print(man1.mgr_count)
