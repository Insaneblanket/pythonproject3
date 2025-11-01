marks = int(input("Enter your marks: "))

if(marks < 40):
    print("You have failed")
elif(marks < 50):
    print("You got C")
elif(marks < 60):
    print("You got B")
elif(marks < 70):
    print("You got A-")
elif(marks < 80):
    print("You got A")
else:
    print("You did outstanding")
