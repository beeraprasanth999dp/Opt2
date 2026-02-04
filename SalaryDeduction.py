#Salary Deduction Calculator
bsal=int(input("Enter base salary:"))
ts=bsal*10/100
ns=bsal*5/100
net_sal=bsal-(ts+ns)
print("Base-Salary:",bsal)
print("deduction-10%:",ts)
print("Insurance deduction-5%:",ns)
print("Net salary",net_sal)
if net_sal >=50000:
    print("High Income")
else:
    print("Standard Income")


