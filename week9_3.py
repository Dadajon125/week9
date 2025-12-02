def reformat_number(phone_number):
    digits = "".join(ch for ch in phone_number if ch.isdigit())

    result = []
    i = 0
    n = len(digits)
    while n - i > 4:
        result.append(digits[i:i+3])
        i += 3

    remaining = n - i

    if remaining == 4:
        result.append(digits[i:i+2])
        result.append(digits[i+2:i+4])
    else:
        
        result.append(digits[i:])

    return "-".join(result)

print(reformat_number("123 456 789"))
print(reformat_number("123-456-7890"))
print(reformat_number("123 45 678"))
print(reformat_number("12"))
print(reformat_number("12345"))
print(reformat_number("--1 23 4-5 6-7--"))
