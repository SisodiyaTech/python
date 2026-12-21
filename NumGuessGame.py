import random

num = random.randint(1,10)


while(num != guess):
    guess = int(input("Guess the number( 1-10 ) : "))

if(num < guess):
        print("Guess Number is big...")
elif(num > guess):
        print("Guess Number is Small...")
else:
        print("Weldone , Your answer is correct 😍😍😍😍")
