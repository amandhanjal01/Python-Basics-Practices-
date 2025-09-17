#write the program to find out weatherr the student pass and fail....

Cs = int(input(" Enter your computer science marks"))
Ms = int(input("Enter your maths marks "))
Ls= int(input("Enter your LS marks"))

totalmarks = Cs+Ms+Ls

average = totalmarks*100/300

print("Avereage marks is " , average)

if(average>75):
    print("awesome")
elif (average>50 and average<75):
  print("good")

else:
    print("You are fail ")