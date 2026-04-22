A = set()
while True:
    a =input("please input set A (type end to end):")
    if not a .lower() =="end":
        A.updata(a)
    else:
        break

B = set()
while True:
    b = input("please input set B (type end to end):")
    if not b .lower() =="end":
        B.update(b)
    else:
        break

print("Intersection",A.intersection(B))