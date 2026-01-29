def calculatebill(billamount,tippercentage):
    totalamount=billamount+(billamount*tippercentage/100)
    print("Please Pay ",totalamount)


bill=int(input("Enter your bill amount"))
tippercentage=int(input("Enter your tip percentage"))
calculatebill(bill,tippercentage)
