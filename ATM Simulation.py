balance = 10000
correct_pin = 1234
attempts = 3

while attempts > 0:
    pin = int(input("Enter PIN: "))

    if pin == correct_pin:
        print("Login Successful")

        while True:
            print("\n1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = int(input("Enter choice: "))

            if choice == 1:
                print("Balance:", balance)

            elif choice == 2:
                amount = int(input("Enter deposit amount: "))
                if amount > 0:
                    balance += amount
                    print("Deposit Successful")
                else:
                    print("Invalid Amount")

            elif choice == 3:
                amount = int(input("Enter withdrawal amount: "))

                if amount <= 0:
                    print("Invalid Amount")
                elif amount <= balance:
                    balance -= amount
                    print("Withdrawal Successful")
                else:
                    print("Insufficient Balance")

            elif choice == 4:
                print("Thank You!")
                break

            else:
                print("Invalid Choice")

        break

    else:
        attempts -= 1
        print("Wrong PIN. Attempts left:", attempts)

if attempts == 0:
    print("ATM Card Blocked")
