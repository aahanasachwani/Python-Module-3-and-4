import array as arr
sample=arr.array("i",[3,9,0,2,9,9,9])
print(sample)

print("The count of nine=",sample.count(9))

sample.reverse()
print("Reverse=",sample)