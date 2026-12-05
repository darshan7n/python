num = int(input("Enter a 5 digit number: "))

second_digit = (num // 1000) % 10
fourth_digit = (num // 10) % 10

sum_digits = second_digit + fourth_digit

print("2nd digit:", second_digit)
print("4th digit:", fourth_digit)
print("Sum of 2nd and 4th digit:", sum_digits)