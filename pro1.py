from datetime import datetime
PIN= 1234
balance= 10000
transactions= []
while True:
    print("Welcome to SBI")
    print("Insert your ATM card")
    inserted= int(input('1-Yes, 0-N0: '))
    if(inserted==1):
        user_pin=int(input("Enter your PIN: "))
        
        if user_pin==PIN:
            print(''' 
                  Available languages:
                  1. English
                  2. Hindi
                  ''')
            language=int(input("Select any one language from above: "))

            print('''
                  1. Deposit
                  2. Withdrawal
                  3. Balance class/mini statement
                  4. Pin check
                  ''')
            option=int(input("Select any one option from above: "))

            if option==1:
                amount=int(input("Enter the amount: "))
                if amount%100==0:
                    print("Cash has been Accepted")
                    balance+=amount
                    transactions.append(amount)
                else:
                    print("Invalid cash/feed")

            elif option==2:
                amount=int(input("Enter the amount: "))
                if amount<balance and amount%100==0:
                    print("Collect your cash")
                    balance-=amount
                    transactions.append(-amount)
                else:
                    print("No Balance/Cash is not available")

            elif option==3:
                datetime =datetime.now()
                date= datetime.strftime("%d/%m/%Y")
                time=datetime.strftime("%I:%M %p")
                print(f'''
                                 STATE BANK OF INDIA
                      
                      DATE: {date}                   TIME: {time}

                      Transactions:
                      ''')
                for transaction in transactions:
                    print(transaction)
                print('Balance:',balance)

            elif option==4:
                old_pin=int(input("Enter your old pin: "))
                if old_pin==PIN:
                    new_pin=int(input('Enter the new pin: '))
                    PIN=new_pin
                else:
                    print("Invalid pin, TRY AGAIN")
                
    else:
        print('You Selected invalid Option')