p1 = "make a lot of money"
p2 = "subscribe now"
p3 = " click this link"
p4 = "win the prize"

para = input(" Enter your para user")

if( (p1 in para) or (p2 in para) or (p3 in para) or (p4 in para)):
    print("This is spam")
else:
    print(para)
