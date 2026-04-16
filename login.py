def login():
    input_username=input("Enter username:")
    input_password=input("Enter password:")

    found=False

    with open("register.txt","r") as file:
        for line in file:
            line=line.strip()
            if not line:
                continue
            if "," in line:
                parts = line.split(",")

            if len(parts) == 2:
                saved_username, saved_password = parts

            if input_username==saved_username and input_password==saved_password:
                found=True
                break
    if found:
        print("login successful!")
    else:
        print("Wrong username or password.")


def register():
    new_username=input("Enter new username:")
    new_password=input("Enter new password:")

    with open("register.txt","r") as file:
        for line in file:
            existing_user=line.strip().split(",")
            if new_username == existing_user[0]:
                print("username already taken. please try another .")

    with open("register.txt","a") as file:
        file.write(new_username + "," + new_password + "\n")
    print("Registered successfully!")

while True:
    print("\n welcome to login system")
    print("1. Login")
    print("2. Register")
    print("3. Exit")


    choice=input("choose (1/2/3):")
    if choice=="1":
        login()
    elif choice=="2":
        register()
    elif choice=="3":
        print("goodbye!!")
        break
    else:
        print("invalid choice ")



