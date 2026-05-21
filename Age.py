age = int(input("Enter your age : "))
if age > 0 and  age < 150 :
    print("Your age is valid")
    if age > 10 and age < 20 :
        print("You are eligible")
    else :
        print("You are not eligible")
else :
    print("Your age is invalid")
