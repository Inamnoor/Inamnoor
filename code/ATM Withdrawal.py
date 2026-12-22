Account_balance=535.8
WA=float(input("enter the withdrawal amount:"))
calculation=Account_balance-WA
if WA>Account_balance:
    print("insufficient balance")
if WA>10000:
    print("You account limit is 10000rs")
else:
    print("Your Remaining amounts is",calculation)
#username login
UN=input("enter your username:")
PW=input("enter your password:")
username="admin"
password="admin1"
if UN==username and PW==password:
    print("login successful")
else:
    print("login failed")


