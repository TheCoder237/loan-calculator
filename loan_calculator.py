print("Loan Growth Calculator")
print("------------------------")

loan = int(input("Loan Amount: $"))
apr = int(input("Annual Percentage Rate (APR): "))
years = int(input("Number of years: "))

print(f"\nStarting Loan: ${loan:,.2f}")
print(f"APR: {apr}%\n")

apr /= 100

for year in range(1,years + 1):
  loan += (loan * apr)
  print(f"Year {year}: ${round(loan,2)}")

