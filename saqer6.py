class Student:
    def __init__(self, name, grad):
        self.name = name
        self.grad = grad

    def is_passed(self):
        if self.grad >= 50:
            return f"{self.name} ناجح"
        else:
            return f"{self.name} راسب"

# مثال على الاستخدام
student1 = Student("أحمد", 60)
print(student1.is_passed())  # أحمد ناجح

student2 = Student("محمد", 40)
print(student2.is_passed())  # محمد راسب