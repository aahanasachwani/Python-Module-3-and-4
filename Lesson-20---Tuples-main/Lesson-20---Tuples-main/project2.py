def flipflop(t):
    e=len(t)-1
    s=0
    while s<e:
        if t[s]!=t[e]:
            return False
        s=s+1
        e=e-1
    return True
if (flipflop((1,2,3,4,4,3,2,1))):
    print("Its a flipflop")
else:
    print("It is not a flipflop")