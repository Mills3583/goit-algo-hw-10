import time

# 1. Greedy algorithm
def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount %= coin
            
    return result

# 2. Dynamic programming algorithm
def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    
    # dp[i] stores the minimum number of coins for amount i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    # coin_used[i] stores the denomination of the last coin for amount i
    coin_used = [-1] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin
                
    if dp[amount] == float('inf'):
        return {}
        
    # Reconstructing the dictionary with coins
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_amount -= coin
        
    return result

# Testing and performance comparison
if __name__ == "__main__":
    test_amounts = [113, 1234, 50023]
    
    print("--- Correctness check ---")
    for am in test_amounts[:2]:
        print(f"Amount: {am}")
        print(f"  Greedy: {find_coins_greedy(am)}")
        print(f"  Dynamic: {find_min_coins(am)}")
        
    print("\n--- Execution time measurement for large amount ---")
    large_amount = 100000
    
    start = time.time()
    find_coins_greedy(large_amount)
    greedy_time = time.time() - start
    
    start = time.time()
    find_min_coins(large_amount)
    dp_time = time.time() - start
    
    print(f"Amount: {large_amount}")
    print(f"  Greedy algorithm time: {greedy_time:.6f} seconds")
    print(f"  Dynamic programming time: {dp_time:.6f} seconds")