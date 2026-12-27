def max_profit(stock):
    if len(stock) < 2:
        return 0
    min_price = stock[0]
    profits = 0

    for price in stock:
        if price < min_price:
            min_price = price
        else:
            gain = price - min_price
            if gain > profits:
                profits = gain
    return profits

print(max_profit([7,1,5,3,6,4]))