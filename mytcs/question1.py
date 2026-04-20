# find max frequency and min frequency element, if frequency is same then return first occurance element
arr = list(map(int,input().split()));
dici = {}
for item in arr:
    if item in dici:
        dici[item] += 1 
    else: 
        dici[item] = 1 

min_freq = float("inf")
max_freq  = float("-inf") 

for val in dici:
    if dici[val] < min_freq:
        min_freq = dici[val]
        min_val = val 
    if dici[val] > max_freq:
        max_freq = dici[val]
        max_val = val 

print(min_val,max_val)