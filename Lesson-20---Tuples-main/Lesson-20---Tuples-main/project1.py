weather=(0,1,0,0,1,0,1,)
sunny=0
rainy=0
for i in range(7):
    if weather[i]==0:
        rainy=rainy+1
    else:
        sunny=sunny+1
if rainy>sunny:
    print("Bad weather")
else:
    print("Good weather")    
