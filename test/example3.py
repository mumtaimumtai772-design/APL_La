principal = 50.0
rate = 0.056  # 5.6% annual interest
years = 40

total = principal
for year in range(1, years + 1):
    interest = total * rate
    total += interest

total_interest = total - principal

print(f"Total Saving (30 years): ${total:.2f}")
print(f"Total Interest: ${total_interest:.2f}")
