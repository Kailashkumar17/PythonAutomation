# voucher pgm with 10% discount
purchase_amount=float(input("\nEnter the amount\n"))
if purchase_amount>=1000:
    discount=.10*purchase_amount
    final_amount=purchase_amount-discount
    print('The discount is ',discount,'The final amount is final_amount',final_amount)
else:
    difference=1000-purchase_amount
    print("Bad luck!!! The purchase amount",purchase_amount," which is less than 1000RS, to avail the offer you need to still purchase worth",difference,'Rs')  
