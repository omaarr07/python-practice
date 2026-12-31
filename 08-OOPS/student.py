class Student:
    class_Year=2024
    nums_students=0
    def __init__(self,name,age):
        self.name=name
        self.age=age
        Student.nums_students+=1
student1=Student("Omar",19)
student3=Student("JOE",19)
student2=Student("andy",19)

print(f"My Graduating Class is {Student.class_Year} has{Student.nums_students}")