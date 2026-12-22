# Task 5: Palindrome Number
# Input  : 121    Output: True
# Input  : 123    Output: False

def palin(number):

    print("number", type(number))

    text = str(number)

    print("text", type(text))

    if text == text[::-1]:

        return True

    else:

        return False

print(palin(121))