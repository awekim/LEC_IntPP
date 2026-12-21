class Employee:
    empCount = 0
    TotalSalary = 0
    MeanSalary = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.empCount += 1
        Employee.TotalSalary += salary
        Employee.MeanSalary = round(Employee.TotalSalary/Employee.empCount,2)

    def displayCount(self):
        print("Total Employee = ", Employee.empCount)

    def displayEmployee(self):
            print("Name: ", self.name, ", Salary: ", self.salary)
 
    def displayMeanSalary(self):
            print("Mean Salary:", Employee.MeanSalary)

emp1 = Employee("Kim", 2000)
emp2 = Employee("Choi", 5000)
emp3 = Employee("Park", 4500)

emp1.displayMeanSalary()

