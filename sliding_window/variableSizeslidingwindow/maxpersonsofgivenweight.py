weights = list(map(int,input().split())) 
max_weigth = int(input()) 
l = 0 
current_weight = 0 
n = len(weights)
passenger_count = 0
for r in range(n):
    current_weight += weights[r] 

    while current_weight > max_weigth:
        current_weight -= weights[l]
        l += 1  
    
    passenger_count = max(passenger_count,r-l+1)
print(passenger_count)

    