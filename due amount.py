product_price=int(input('Product price'))
paid_amount=int(input('Paid price: '))
due_amount=product_price-paid_amount
if product_price==paid_amount:
    print('All amount paid')
else:
    print(f"paid amount is {paid_amount}. Due amount{due_amount}")