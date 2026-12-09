import re

pattern = r"^hello"
text = "hello,world"

match = re.match(pattern, text)

if match:
    print("Match found")
else:
    print("Match not found")

    # import re



import re

pattern = r"Batman|Superman"
text = "i have met batman"

match = re.search(pattern, text, re.IGNORECASE)

print(f"Match found: {bool(match)}")


import re

pattern = r"foo(?!bar)"
text = "footer"

match = re.search(pattern, text)

print(f"Match found: {bool(match)}")


import re 
text="price is $500 ans $1000"
pattern=r"(?<=\$)\d+"
result=re.findall(pattern,text)
print(result)


# import re

# email = input("Enter email: ")

# pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

# if re.fullmatch(pattern, email):
#     print("Valid Email")
# else:
#     print("Invalid Email")

    # lambda function with recusion
   
is_even = lambda x: x % 2 == 0


def sum_even(n):
    if n < 0:
        return 0

    if is_even(n):
        return n + sum_even(n-2)
    else:
        return sum_even(n-1)



print(sum_even(10))
print(sum_even(20))