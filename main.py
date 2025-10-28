def printpowerset(set, set_size):
    power_set_size = 2**set_size
    outer = 0
    inner = 0 
    for outer in range(0, power_set_size):
        for inner in range(0, set_size):
            if((outer & (1<<inner))>0):
                print(set[inner],ends='')
        print()
size=int(input("enter array size:"))
set=[]
for i in range(0, size):
    n=int(input("eter element:"))
    set.append(n)
printpowerset(set,len(set))
        