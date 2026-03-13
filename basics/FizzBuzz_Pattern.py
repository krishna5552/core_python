# FizzBuzz
# Print numbers from 1 to 100, but replace multiples with words.
# Rules

# Multiple of 3 → print Fizz
# Multiple of 5 → print Buzz
# Multiple of both 3 and 5 → print FizzBuzz
# Otherwise → print the number
# At the end, print how many times each word appeared

counter = {"Fizz" : 0,"Buzz" : 0,"FizzBuzz" : 0}

for num in range(1,101):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
        counter["FizzBuzz"] += 1
    elif num % 5 == 0:
        print("Buzz")
        counter["Buzz"] += 1
    elif num % 3 == 0 :
        print("Fizz")
        counter["Fizz"] += 1
    else:
        print(num)
print(f"Fizz count: {counter["Fizz"]}")
print(f"Buzz count: {counter["Buzz"]}")
print(f"FizzBuzz count: {counter["FizzBuzz"]}")

# Recommended approach

"""
# Use a mapping for easy scaling
RULES = {3: "Fizz", 5: "Buzz"}
counts = {label: 0 for label in RULES.values()}
counts["FizzBuzz"] = 0

for num in range(1, 101):
    output = ""
    
    # Check each rule dynamically
    for divisor, label in RULES.items():
        if num % divisor == 0:
            output += label
            
    if not output:
        print(num)
    else:
        print(output)
        counts[output] += 1

# Display results
for label, count in counts.items():
    print(f"{label} count: {count}")
    """
