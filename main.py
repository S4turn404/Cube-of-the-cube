#Define a function to find a cube and define another function which let execute the cube function if the number is divisible by 3

def cube(num):
    print(f"{num * num * num}")

num = float(input("Enter a number: "))
if num % 3 == 0:
    cube(num)
else:
    print("This number is not divisible. We can't cube it.")