x=0
while x <= 100:
    if x % 3 == 0:
        print("zizz")
    if x % 5 == 0:
        print("bubb")
    if x % 3 == 0 and x % 5 == 0:
        print("zizzbubb")
    x+=1