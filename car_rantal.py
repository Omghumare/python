print("wellcome to car rental")
name=input("Enter your  name=")
SUV_rent=2000
SUV_deposit=7000
Sedan_rent=5000
Sedan_deposit=10000
MVP_rent=11000
MVP_deposit=15000
while True:
    cho=input("what type of car would you perfer in \n 1. SUV \n 2. Sedan \n 3. MPV \n =")
              

    if cho =="SUV":
        cho1=input("Which car you wnat to rent \n 1. Fortuner \n 2. renge rover \n 3. LC \n 4. Endeavour \n =")
        rent=SUV_rent
        Deposit=SUV_deposit
    elif cho == "Sedan":
        cho1=input("Which car you want to rent \n 1. honda city \n 2. honda accord \n 3. slavia \n 4. verna \n =")
        rent=Sedan_rent
        Deposit= Sedan_deposit
    elif cho == "MPV":
        cho1=input("Which car you want rent \n 1. Innova \n 2. Innova hycross \n 3. Innova crysta \n 4. Ertiga \n")  
        rent=MVP_rent
        Deposit=MVP_deposit
    else:
        print("car is not avalable or spelling mistake")
        break
    days=int(input("how many days you rent a car="))
    total_rent=rent*days
    print("total_ rent=",total_rent)
    total_charge=(total_rent+Deposit)
    print("total charge=",total_charge)
    print("!!thank you for visiting!!")
    break
    