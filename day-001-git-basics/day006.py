# # for i in range(0,10,2):
# #     print(i)
# # zeb="waleed"
# # for letter in zeb:
# #     print(letter)    
# # count=1
# # while count<=2:
# #     print(count)
# #     break
# import time                          # tool for time

# start = time.perf_counter()          # note the clock before
# total = 0
# for i in range(1_000_000):           # underscores just make big numbers readable
#     total += i                       # same as total = total + i
# end = time.perf_counter()            # note the clock after

# print(f"Took {end - start:.4f} seconds")    # :.4f shows 4 decimal places
import time
start=time.perf_counter()
total=0
for i in range(1000000):
    total=+1
end=time.perf_counter()
print(f"the total time is {end - start:.4f} seconds")
