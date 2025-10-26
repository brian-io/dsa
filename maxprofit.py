def max_profit_with_two_transactions(prices):
    n = len(prices)
    if n <= 1:
        return 0
    
    # Let's rework this to be more efficient
    # Compute the maximum profit with at most one transaction up to day i
    first_transaction = [0] * n
    min_price = prices[0]
    
    for i in range(1, n):
        min_price = min(min_price, prices[i])
        first_transaction[i] = max(first_transaction[i-1], prices[i] - min_price)
    
    # Compute the maximum profit with at most two transactions
    max_profit = first_transaction[-1]  # Best we can do with one transaction
    max_price = prices[-1]
    second_transaction = 0
    
    for i in range(n-2, -1, -1):
        max_price = max(max_price, prices[i])
        # The maximum profit with a second transaction selling before day i
        second_transaction = max(second_transaction, max_price - prices[i])
        # The maximum profit with first transaction up to day i and second transaction after day i
        max_profit = max(max_profit, first_transaction[i] + second_transaction)
    
    return max_profit

prices = [130,100,57,3,195,146,82,28,56,33,196,1,196,138,184,83,93,114,77,135,193,58,193,123,176,60,83,173,69]
print(max_profit_with_two_transactions(prices))

# def max_profit(prices):
#     min_price = float('inf')
#     max_profit = 0

#     for price in prices:
#         if price < min_price:
#             min_price = price
#         profit = price - min_price
#         if profit > max_profit:
#             max_profit = profit

#     return max_profit

# prices = [16,145,102,174,175,35,197,11,60,60,34,147,2,80,146,35,78,90,193,76,122,197,122,78,37,106,27,156]
# print(max_profit(prices))


def max_profit_k_transactions(k, prices):
    n = len(prices)
    if n == 0 or k == 0:
        return 0
    if k >= n // 2:
        # Unlimited transactions case
        return sum(max(prices[i + 1] - prices[i], 0) for i in range(n - 1))
    
    # DP table
    dp = [[0] * n for _ in range(k + 1)]

    for t in range(1, k + 1):
        max_diff = -prices[0]
        for d in range(1, n):
            dp[t][d] = max(dp[t][d - 1], prices[d] + max_diff)
            max_diff = max(max_diff, dp[t - 1][d] - prices[d])

    return dp[k][n - 1]

k = 10
prices = [183,110,149,188,100,98,135,87,131,23,13,141,57,113,192,120,190,84,51,123,161,36,12,64,76,169,74,195,199,165,96,96,182,151,189,200,41,36,13,80,167,7,159,73,91,142,163]

max_profit_k_transactions(k, prices)
