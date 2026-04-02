import random

#Luhn Algorithm
card_number = '3141598279144478'

def clean_and_reverse(card_number):
    # remove any spaces or dashes from the card number
    # and reverse the order of the digits
    for char in card_number:
        if char == '-' or char == ' ':
            card_number = card_number.replace(char, '')
    reversed_number = card_number[-1::-1]
    return reversed_number

def main(number):
    # run the Luhn Algorithm on the card number
    reversed_number = clean_and_reverse(number)
    odd_digits = reversed_number[::2]
    even_digits = reversed_number[1::2]
    odd_sum = sum(int(digit) for digit in odd_digits)
    even_sum = 0
    for digit in even_digits:
        # double each of the even digits
        # if the result is greater than 9, subtract 9 from it
        doubled_digit = int(digit) * 2
        if doubled_digit > 9:
            even_sum += doubled_digit // 10 + doubled_digit % 10
        else:
            even_sum += doubled_digit
    
    total_sum = odd_sum + even_sum
    if total_sum % 10 == 0:
        print('VALID')
    else:
        print('INVALID')

def generate_valid_card_number():
    # generate a random 16-digit card number
    # and test it against the Luhn Algorithm
    while True:
        card_number = ''.join(str(random.randint(0,9)) for _ in range(16))
        reversed_number = card_number[-1::-1]
        odd_digits = reversed_number[::2]
        even_digits = reversed_number[1::2]
        odd_sum = sum(int(digit) for digit in odd_digits)
        even_sum = 0
        for digit in even_digits:
            # double each of the even digits
            # if the result is greater than 9, split the digits and add them
            doubled_digit = int(digit) * 2
            if doubled_digit > 9:
                even_sum += doubled_digit // 10 + doubled_digit % 10
            else:
                even_sum += doubled_digit
        total_sum = odd_sum + even_sum
        if total_sum % 10 == 0:
            break
    return card_number


main(card_number)
print(generate_valid_card_number())

