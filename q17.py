correct_password = "python123"

for i in range(1, 5):

    password = input("Enter password: ")

    if password == correct_password:
        print("Correct password!")
        break

    else:
        print("Incorrect password")

else:
    print("Too many incorrect attempts!")