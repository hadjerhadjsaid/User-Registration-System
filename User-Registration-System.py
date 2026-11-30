users = {}


# Register function
def register_user(name, email, password):

    if not name:
        print("Name is required")
        return False

    if "@" not in email:
        print("Invalid email")
        return False

    if len(password) < 8:
        print("Password must be at least 8 characters")
        return False

    if email in users:
        print("Email already exists")
        return False

    user = {
        "name": name,
        "email": email,
        "password": password
    }

    users[email] = user

    print("Registration successful!")
    return True


# Login function
def login_user(email, password):

    if email in users:
        if users[email]["password"] == password:
            print("Login successful!")
            return True

    print("Invalid email or password")
    return False


# Main program
while True:

    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":

        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        register_user(name, email, password)

    elif choice == "2":

        email = input("Enter email: ")
        password = input("Enter password: ")

        login_user(email, password)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")