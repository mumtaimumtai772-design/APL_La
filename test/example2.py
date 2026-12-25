monthly_deposit = 50.0
annual_rate = 0.03  # 3% per year
monthly_rate = annual_rate / 12
months = 12

total_saving = 0.0
for month in range(1, months + 1):
    total_saving += monthly_deposit
    interest = total_saving * monthly_rate
    total_saving += interest

total_deposited = monthly_deposit * months
total_interest = total_saving - total_deposited

print(f"Total Saving (1 year): ${total_saving:.2f}")
print(f"Total Interest Earned: ${total_interest:.2f}")