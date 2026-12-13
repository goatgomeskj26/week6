password = "python123"
logged_in = False

while logged_in == False:
    entry = input("Enter password: ")

    if entry == password:
        logged_in = True
        print("Login successful!")
    else:
        print("Incorrect password. Try again.")