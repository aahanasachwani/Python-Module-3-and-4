dict={98:99 , 88:89 , 77:99 , 33:99 , 67:99}
res=0
for key in dict:
    if dict[key]==99:
        res=res+1
print("The number 99 appears in the dictionary is ",res)