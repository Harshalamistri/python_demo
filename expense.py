#experiment 1 :  income and expense tarcker

#take user input
income = float(input("Enter income amount: "))
expense = float(input("Enter expense amount: "))

#store data in file
file = open("finance.txt", "a")
file.write(str(income) + "," + str(expense)+ "\n")
file.close()

#read data and calculate totals
total_income = 0
total_expense = 0

file = open("finance.txt", "r")

for line in file:
    data = line.strip().split(",")
    total_income += float(data[0])
    total_expense += float(data[1])
file.close()

#calculate balance
balance = total_income - total_expense
print("Total balance ", balance)
