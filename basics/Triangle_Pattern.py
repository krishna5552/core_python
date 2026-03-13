# Triangle Patterns
# Given a height n entered by the user, print 4 patterns:
# Input
# Enter height: 5
# Pattern 1 — Solid Right Triangle
# *
# **
# ***
# ****
# *****
# Pattern 2 — Upside Down Triangle
# *****
# ****
# ***
# **
# *
# Pattern 3 — Hollow Triangle
# *
# **
# * *
# *  *
# *****
# Pattern 4 — Number Triangle
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
n = 5
for i in range(1,n+1):
    print('*' * i)
print("____________________")
for i in range(n,0,-1):
    print('*' * i)
print("____________________")
for i in range(1,n+1):
    out_str = ""
    counter = 1
    while counter <= i:
        out_str += str(counter) + " "
        counter += 1
    print(out_str)
print("____________________")
for i in range(1,n+1):
    if i == 1 or i == n:
        print('*' * i)
    else:
        out_str  = "*" + (" " * (i-2)) + "*"
        print(out_str)