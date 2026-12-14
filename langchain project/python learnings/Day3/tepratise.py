name = 'Robin is robin in Rolland'

def testPractice(name):

    lname = name.lower()

    print(f"lname", lname)

    context = ""

    for char in lname:

        if char.isalpha() or char == " ":

            context += char

            print(f"context", context)

            return context

    findSecondname 

            