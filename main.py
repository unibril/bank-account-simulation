from db import get_connection, initialize_db
from transactions import transactions
from authentication import login, reset_password, sign_up 
initialize_db()

print("Welcome to Unibril's Finance Tracker!")
logged_in = False
userid = None
while not logged_in:
    intial = input("Login or SignUp or Resetpassword ").lower().strip()
    if intial.lower() =="login":
        print("Enter your userid and password to log in.")
        while True: 
            try:            
                userid = int(input("Userid: "))
                break
            except ValueError:
                print("Invalid input. Please enter a numeric user ID.")
        while True:
            try:
                password = input("Password: ")
                if len(password) < 6:
                    raise ValueError("Password must be at least 6 characters long.")
                logged_in = login(userid, password)
                break
            except ValueError as e:
                print(e)
    elif intial.lower() == "signup":
        print("Enter your name and password to sign up.")
        name = input("Name: ")
        password = input("Password: ")
        userid = sign_up(name, password)
        if userid:
            print("You can now log in with your new credentials.")
    elif intial.lower().strip() == "resetpassword":
        userid = int(input("Enter your userid: "))
        username = input("Enter your username: ")
        new_password = input("Enter new password: ")
        reset_password(userid, username, new_password)
        
    else:
        print("Invalid option. Please enter 'Login' or 'SignUp'.")

transactions(userid)