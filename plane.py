import sys

if len(sys.argv) == 5:
    plan_name = sys.argv[1]
    speed = int(sys.argv[2])
    validity = int(sys.argv[3])
    price = int(sys.argv[4])
else:
    plan_name = "xyz"
    speed = 100
    validity = 20
    price = 100000

print("\n------ plan summary ------\n")
print("Plan Name:",plan_name)
print("Speed     :", speed )
print("Validity : ",validity)
print("Price :", price)