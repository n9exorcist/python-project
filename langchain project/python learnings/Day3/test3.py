# Rotate a list by one step to the right
# Input  : [1, 2, 3, 4]   Output: [4, 1, 2, 3]
# Input  : [5]            Output: [5]

def rotateKey(num):

    numbers = num[-1]

    print(numbers)

    numbersRest = []


    for nums in num:

        if nums != numbers:

            numbersRest.append(nums)

            print("numbersRest", numbersRest)

    rerun = [numbers] + numbersRest

    return rerun



print(rotateKey([1, 2, 3, 4]))