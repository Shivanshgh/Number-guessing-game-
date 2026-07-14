import random
try:
    x=int(input("Enter the starting range"))
    y=int(input("Enter the ending range"))
    rand_int=random.randint(x,y)
    z=0
    while(z != rand_int):
        z=int(input("Enter guess"))
except ValueError:
    print("Please enter valid integers.")
else:
    if z != rand_int:
        if z>rand_int:
            print("Lower")
        if z<rand_int:
            print("Higher")
print("You guessed it right")



