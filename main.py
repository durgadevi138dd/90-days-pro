import datetime

def greet_user(name):
    if not name:
        return "plz tell your good name"
    return f"Hi {name},Welcome to 90-days journey!"

user_name = input("Your gud name")
message = greet_user(user_name.strip())
print(message)

with open("journey_log.txt","a")as file:
    today=datetime.date.today()
    file.write(f"{user_name} started day 1 on {today}\n")
print("log saved! check ourney_log.txt")