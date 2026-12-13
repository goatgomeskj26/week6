password = "python123"
logged_in = False
attempts = 0

while logged_in == False and attempts < 3:
    entry = input("Enter password: ")
    attempts = attempts + 1

    if entry == password:
        logged_in = True
        print("Login successful!")
    else:
        print("Incorrect password. Try again.")

if logged_in == False:
    print("Too many attempts. Access denied.")