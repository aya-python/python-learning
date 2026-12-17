def count_cheap(prices,max_price):
    计数器 = 0
    prices = [25000,4500,6000,1500]
    for n in prices:
        if prices <= max_price:
            计数器 = 计数器 + 1
    print(f"一共有{计数器}件买的起")