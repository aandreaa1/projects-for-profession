 # Task list

def add_task(current_list):
    """ Takes the list, adds an item, and returns the new version."""
    new_task = input("What task would you like to add? ")
    updated_list = current_list + [new_task]
    print("Task added!")
    return updated_list

def show_tasks(current_list):
    if current_list == []:
        print("\n--- Your list is empty! ---")
    else:
        print("\n--- YOUR TO-DO LIST ---")
        number = 1
        for item in current_list:
                print(str(number) + ". " + item)
                number = number + 1


def remove_task(current_list):
    """ Takes an item from the list and cuts it out, returns the new version."""
    show_tasks(current_list)
    if current_list != []:
        # BUG FIX we must define index using the users choice
        choice = input("Enter task number to delete: ")
        index = int(choice) - 1
        updated_list = current_list[:index] + current_list[index +1:]
        print("Task removed.")
        return updated_list
        return current_list

def main():
    tasks = []
    keep_going = True
    while keep_going:
        print("\n1. Add 2. View 3. Remove 4. Exit.")
        choice = input("Select: ")

        if choice == "1":
            tasks = add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            tasks = remove_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            keep_going = False
        else:
            print("Invalid choice.")

# to run program
main()

