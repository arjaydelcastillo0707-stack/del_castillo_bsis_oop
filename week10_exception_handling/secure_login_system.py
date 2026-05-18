try:
    apd_user = input("Enter username: ")
    apd_pass = input("Enter password: ")

    if apd_user == "" or apd_pass == "":
        print("Username and password cannot be empty.")

    else:
        if apd_user == "arjay" and apd_pass == "123":
            print("Login Successful!")

        else:
            print("Invalid username or password.")

except Exception:
    print("Error: Incorrect input format.")