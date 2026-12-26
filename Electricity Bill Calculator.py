units = int(input("Enter units: "))

if units < 0:
    print("Invalid Units")
elif units <= 100:
    bill = units * 2
    print("Bill:", bill)
elif units <= 200:
    bill = 200 + (units - 100) * 3
    print("Bill:", bill)
elif units <= 300:
    bill = 500 + (units - 200) * 5
    print("Bill:", bill)
else:
    bill = 1000 + (units - 300) * 7
    print("Bill:", bill)
