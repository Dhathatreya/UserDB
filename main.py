from dbHelper import DBHelper


def main():
    db = DBHelper()
    while True:
        print("press 1 to insert new user")
        print("press 2 to display all users")
        print("press 3 to delete user")
        print("press 4 to update user")
        print("press 5 to exit program")
        print()
        try:
            choice = int(input("Enter your choice: "))
            if (choice == 1):
                uid = int(input("Enter user id:"))
                name = input("Enter name")
                phone = input("Enter number")
                db.insert_user(uid, name, phone)
                # insert user
                pass
            elif choice == 2:
                # display user
                db.fetch_all()
                pass

            elif choice == 3:
                # delete user
                uid = int(input("Enter user id to delete:"))
                db.delete_user(uid)
                pass
            elif choice == 4:
                # update user
                uid = int(input("Enter user id:"))
                name = input("Enter new name")
                phone = input("Enter new number")
                db.update_user(uid, name, phone)
                pass
            elif choice == 5:
                # exit program
                print("Exiting program...")
                break
            else:
                print("invalid input try again")
        except ValueError:
            print("Please enter a number between 1 and 5")
        except Exception as e:
            print(f"An error occurred: {e}")
            print("invalid input try again")


# checks if name of file is main and then runs main()
if __name__ == "__main__":
    main()

# Main Coding
# helper = DBHelper()
# helper.insert_user(2608, "Dhathu", "7021421565")
# helper.insert_user(1903, "Sameer", "9004420766")
# helper.insert_user(2004, "Banana", "Ban")
# helper.fetch_all()
# helper.fetch_one(2608)
# helper.delete_user(2004)
# helper.fetch_all()
# helper.update_user(2004, "Nana", "Nana")
