import datetime
shopping_list = []
print("Welcome to your shopping list app da!")
print("commands: add, show, remove, save, quit")

while True: 
    command = input("\n Enna pannanum? (add/show/remove/save/quit):").strip().lower()

    if command == "add":
        item = input ("enna item add pannanum?").strip()
        shopping_list.append(item)
        print(f"added:{item}")

    elif command == "show":
        print("\n Un shopping list:")
        if not shopping_list:
            print("Empty da! add pannu")
        else:
            for i, item in enumerate(shopping_list,1):
                print("f {i}.{item}")

    elif command == "remove":
        if not shopping_list:
            print("list empty da!")
        else:
            print("current list:")
            for i, item in enumerate(shopping_list,1):
                print(f"{i}.{item}")
            try:
                num = int(input("enter number remove pannanum?"))
                removed = shopping_list.pop(num-1)
                print(f"remove:{removed}❌")
            except:
                print("wrong number da!")

    elif command == "save":
        with open ("shopping_log.txt","a") as f:
            today = datetime.date.today()
            f.write(f"\n---{today} shopping list ---\n")
            for item in shopping_list:
                f.write(f"{item}\n")
        print("shopping list saved to shopping_log.txt da!")
    elif command == "quit":
        print("bye da! nalla shop pannu! see you tommarow day3 🔥")
        break
    else:
        print("wrong command da! only add/show/remove/save/quite")