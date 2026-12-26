
name = input("Enter Employee Name: ")
basic = float(input("Enter Basic Salary: "))

if basic <= 0:
    print("Invalid Salary")
else:
    hra = basic * 0.20
    da = basic * 0.10
    pf = basic * 0.12
    gross = basic + hra + da
    net = gross - pf

    print("\n===== SALARY DETAILS =====")
    print("Employee:", name)
    print("Basic Salary:", basic)
    print("HRA:", hra)
    print("DA:", da)
    print("PF:", pf)
    print("Gross Salary:", gross)
    print("Net Salary:", net)
