def mincandies(rating):
    n = len(rating)
    candies = [1] * n

    for i in range(1,n):
        if rating[i]>rating[i-1]:
            candies[i] = candies[i-1] + 2


    for i in range(n-2,-1,-1):
        if rating[i] > rating[i+1]:
            candies[i] = max(candies[i],candies[i+1] + 2)

    return sum(candies)


print(f"total candies : {mincandies([1,0,2])}")