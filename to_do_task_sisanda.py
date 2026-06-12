def create_menu():
    return ['View Task','Add Task', 'Remove Task', 'Exit' ]

def display_menu(menu):    
    for index, menu in enumerate(menu,1):
        print(f"{index}. {menu}")

def user_choice(menu):
    while True:
        choice = int(input("Enter your choice between (1-4): "))
        if 1 <= choice <= len(menu):
            #return choice
            break
        else:
            print("Invalid choice")
            #return None
            continue
tasks = [ ]
def view_tasks():
    if len(tasks) > 0:
        print("Here is a list of your tasks: ")
        for index, task in enumerate(tasks,1):
            
            print(f" {index}. {task}")

    else:
        print("The are no tasks added")
        
    
def add_tasks():
    while True:
    
        user_task = input("Enter the task you want to add: ")
        tasks.append(user_task)

        to_continue = input("To continue adding tasks enter 'y' else 'n' to stop: ")
        if to_continue == 'y':
            continue

        elif to_continue == 'n':
            break

def  remove_tasks():
    to_remove = int(input("Enter the index of the task you want to remove: "))
    del tasks[to_remove-1]


            
def main():
    menu = create_menu()
    while True:
        display_menu(menu)
        choice = user_choice(menu)

        if choice == 1: 
            view_tasks()
        
        elif choice == 2:
            add_tasks() 
        
        elif choice == 3: 
            remove_tasks()

        elif choice == 4: 
            break   
main()        
            





