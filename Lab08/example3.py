Score = [45, 35, 60, 99, 37, 42, 51]
Pass = [x for x in Score if x > 50]
Fail = [x for x in Score if x < 50]

if i < 50:
    print("Fail")
else:
    print("Pass")