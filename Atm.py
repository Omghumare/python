login_pin=1234
transaction_pin=9876
balance=500000.00 
print=("!!!wellcome to xyz bank!!!")
for i in range(3):
    pin=int(input("Enter a login pin="))
    if pin==login_pin:
        print("hello mr.qwerty")
        print("your avelable balance is 500000.00")
        a=int(input("how much you want to withdraw?"))
        b=int(input("Enter your transaction pin"))
        if transaction_pin==b:
            if a<=500000.00:
                print=("trasaction is successfull")
                print=("available balance rs.",500000.00-a)
            else:
                print("invalid pin")
                break
