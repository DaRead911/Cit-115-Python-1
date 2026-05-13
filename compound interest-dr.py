#David Read
#Compund Interest
#2/23/26
#What I liked about this assignment is that it challanged me to stay organized and pay attention to the minor details.
#I struggled in the begining with not double checking an messed me up multiple times
#Without the () the formula wouldnt be organized nor would it even be the formula.
#


# Gathering user data
start_balance = float(input("Starting balance: "))
yearly_rate = float(input("Yearly interest rate (as a %): "))
frequency = float(input("Compounding periods per year: "))
num_years = int(input("Number of years: "))

# Math logic
annual_decimal = (yearly_rate / 100)
total_balance = start_balance * (1 + annual_decimal / frequency)**(num_years * frequency)

# Display result
print("\nAfter {} years, the account balance will be: ${:,.2f}".format(num_years, total_balance))

