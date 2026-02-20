class employee:
    empid=0
    def __init__(self,name,age,desg):
        self.name=name
        self.age=age
        self.desg=desg
        employee.empid+=1
    def getemployee(self):
        print("employee id:",employee.empid)
        print("employee name:",self.name)
        print("employee age:",self.age)
        print("employee desg:",self.desg)
e=employee("nickson",24,"trainee")
e.getemployee()

class developer(employee):
    def __init__(self,name,age,desg,resp):
        super().__init__(name,age,desg)
        self.resp=resp
    def getemployee(self):
        super().getemployee()
        print("employee resp:",self.resp)
e1=developer("girish",21,"trainee",["coding","testing"])
e1.getemployee()
