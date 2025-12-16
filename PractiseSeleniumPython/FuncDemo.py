def add(a,b):
    return a+b


print(add(200,300))


def sub(a,b):
    print(a-b)


sub(200,300)


def GreetUser(username):
    print("hello" + username + "!welcome to python course")


GreetUser(" Faizan ")


def calculateavg(n1, n2, n3):
    return (n1 + n2 + n3) / 3


print("{}{}".format("The average of 10, 20, and 30 is ", calculateavg(10, 20, 30)))

