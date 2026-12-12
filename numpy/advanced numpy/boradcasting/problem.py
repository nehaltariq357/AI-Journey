
# without braodcasting , to see wahts the prblem

prices = [100,200,300]

discount = 10

final_prices = []

for i in prices:
    final_price = i - (i*discount/100)
    final_prices.append(final_price)


print(final_prices) # [90.0, 180.0, 270.0]