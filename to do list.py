task = []

def show_task():
    print("=========================")
    print("your to-do list :\n")
    num = 1
    for t in task:
       print(F"{num}. {t}")
       num +=1
    print("=========================")

def add_task():
    while True:
     add = input("add your task or exit to quit : ")
      
     if add == "exit":
       break
     else:
        task.append(add) 


def remove_task():
   remove = int(input("Enter task number to remove task : "))
   real_index = remove -1 
   task.pop(real_index)
   print("=========================")
   num = 1
   print("\n here are your remaining task :\n")
   for t in task:
    print(F"{num}. {t}")
    num +=1
   print("=========================")
   

while True:
    
 print("\n====to-do list====")
 print("1. Show task")
 print("2. Add task")
 print("3. Remove task")
 print("4. Exit\n ")

 choice = input("Enter your choice :")

 if choice == "1":
    show_task()
 elif choice == "2":
    add_task()
 elif choice == "3":
    remove_task()
 elif choice == "4":
    break
 else:
    print("invalid choice")