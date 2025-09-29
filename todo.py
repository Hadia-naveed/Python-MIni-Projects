todo_list = []

def add():
    todo=input("Enter todo to add:")
    todo_list.append(todo)
    print("todo added succesfully")
def remove():
    for idx,todo in enumerate(todo_list,start=1):
        print(f"{idx}. {todo}.")
    num = int(input("Enter todo number to remove"))
    todo_list.pop(num-1)
    print("Todo removed")
def view():
    for idx,todo in enumerate(todo_list):
        print(f"{idx}. {todo}.")

while True:
    print("1.Add")
    print("2.Remove")
    print("3.View")
    print("4.Exir")
    choice = input("Enter chioce(1-4):")

    match choice:
        case '1':
            add()
        case '2':
            remove()
        case '3':
            view()
        case '4':
            exit()
        case '_':
            print("invalid")
                
