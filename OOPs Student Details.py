class Student:
    def __init__(self, Name, Regno, Branch, subjects, marks, PhoneNumber):
        self.Name = Name
        self.Regno = Regno
        self.Branch = Branch
        self.subjects = subjects
        self.marks = marks
        self.PhoneNumber = PhoneNumber
        
    def display(self):
        print("---Student details---")
        print("Name:", self.Name)
        print("Registration Number:", self.Regno)
        print("Branch:", self.Branch)
        print("Subjects:", self.subjects)
        print("Marks:", self.marks)
        print("Phone Number:", self.PhoneNumber)
        
s1=Student("Siva", 
           12345, 
           "Computer Science", 
           "python", 
           85, 
           9092785987)
s2=Student("Shanmugam", 
           67890, 
           "Mechanical Engineering", 
           "Strength of Materials", 
           88, 
           9087654321)
s3=Student("Suriya", 
           54321, 
           "Electrical Engineering", 
           "Circuit Analysis", 
           80, 
           9076543210)
s1.display()
s2.display()
s3.display()