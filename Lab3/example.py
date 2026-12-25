T = [-3, 2, 10, -4, 25, 50, 7, -8]

deposit = [i for i in  T if i > 0]
withdraw = [i for i in T if i < 0]

deposit_sum = sum(deposit)
withdraw_sum = sum(withdraw)
balance = deposit_sum + withdraw_sum 

print("Deposit:", deposit, "Sum:", deposit_sum)
print("Withdraw:", withdraw, "Sum:", withdraw_sum)
print("Balance:", balance)