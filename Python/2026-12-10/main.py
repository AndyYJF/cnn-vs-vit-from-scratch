money = 5000000

def check_money():
    global money
    print(f"{money}")

def withdraw(miner):
    global money
    money = money - miner
    return money

def deposit(add):
    global money
    money = money + add
    return money

def main_menu():
    print("hello,please choose a number\n")
    print("1.check_money\n2.withdraw\n3.deposit\n")
    choose = input()
    return choose


name = input("Enter your name: ")
while 1:
    user_choose = main_menu()
    if 1 == int(user_choose):
        check_money()
    elif 2 == int(user_choose):
        withdraw(int(input("存多少？")))
    elif 3 == int(user_choose):
        deposit(int(input("取多少？")))
    else:
        print("wrong num")

