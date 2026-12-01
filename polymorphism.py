class Employee:
  def calculate_salary(self):
    self.salary= ""
    
class PermanentEmployee(Employee):
  def calculate_salary(self):
      self.basic_salary=50000
      self.bonus=5000
      self.salary=self.basic_salary+self.bonus
      print("Permanent Employees Salary: ",self.salary)

class ContractEmployee(Employee):
  def calculate_salary(self):
      self.working_hour=8
      self.hourly_rate=300
      self.salary=self.working_hour*self.hourly_rate
      print("Contract Employees Salary: ",self.salary) 

class Intern(Employee):
  def calculate_salary(self):
      self.Daily_stipend=60
      self.working_hour=8
      self.salary=self.Daily_stipend*self.working_hour
      print("Interns Salary: ",self.salary)
obj1 = PermanentEmployee()
obj1.calculate_salary()
obj2 = ContractEmployee()
obj2.calculate_salary()
obj3 = Intern()
obj3.calculate_salary()
