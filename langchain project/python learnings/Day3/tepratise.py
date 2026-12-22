def findbig(num):

    biggestnumber = num[0]

    for no in num:

        if no >  biggestnumber:

            biggestnumber = no

    return biggestnumber


print("find", findbig([2, 9, 3, 8]))
