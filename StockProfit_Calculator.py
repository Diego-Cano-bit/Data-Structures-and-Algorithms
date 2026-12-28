# Commented by Antigravity
#
# Stock Profit Calculator (Best Time to Buy and Sell Stock)
# ---------------------------------------------------------
# Given a list of daily stock prices, finds the maximum profit possible from
# a single buy followed by a single sell on a later day.
#
# Approach (Greedy / Single Pass):
#   - Track the lowest price seen so far (`min_price`).
#   - At each day, either update `min_price` if a cheaper day is found,
#     or calculate the profit if selling today and update `profits` if it's higher.
#   - Returns 0 if no profitable trade is possible (or fewer than 2 days exist).
#
# Time Complexity:  O(n) (single pass through the price list)
# Space Complexity: O(1) (only uses a few scalar variables)

def max_profit(stock):
    # You need at least 2 days (one to buy, one to sell) to make a profit.
    if len(stock) < 2:
        return 0
    # Start by assuming the first day has the lowest buying price.
    min_price = stock[0]
    # Best profit found so far (0 means no trade).
    profits = 0

    for price in stock:
        if price < min_price:
            # Found a lower price to buy at for future days.
            min_price = price
        else:
            # Calculate profit if we bought at `min_price` and sold today.
            gain = price - min_price
            # Update the maximum profit if today's trade beats the best so far.
            if gain > profits:
                profits = gain
    return profits

# Example test: buy at 1 (index 1), sell at 6 (index 4) -> profit = 5
print(max_profit([7,1,5,3,6,4]))