#mobile password strength checker
password = input("eneter password:")
#checking conditions
has_upper = False
has_lower = False
has_digit = False
has_special = False
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    else:
        has_special = True
length = len(password)
if length < 6:
    print("weak password")
elif length >= 6 and length <= 10:
    if has_lower and has_digit:
        print("medium password")
    else:
        print("weak password")
elif length > 10:
    if has_upper and has_lower and has_digit and has_special:
        print("strong password")
    else:
        print("medium password")

