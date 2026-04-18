from typing import List

def maxProfit(prices: List[int]) -> int:
    lowestBuyPrice = prices[0]
    maxProfit = 0

    for price in prices:
        lowestBuyPrice = price if price < lowestBuyPrice else lowestBuyPrice

        profit = price - lowestBuyPrice
        maxProfit = profit if profit > maxProfit else maxProfit
    
    return maxProfit


def main():
    prices: List[int] = [10,8,7,5,2]
    print(maxProfit(prices))

main()