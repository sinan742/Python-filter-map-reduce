nums = [10, 15, 20, 25, 30]

#filter
filt = list(filter(lambda n: n % 2 == 0, nums))

print(filt)

#map
mapmeth = list(map(lambda x : x * 2,nums))

print(mapmeth)

#reduce

from functools import reduce

reduc = reduce(lambda a,b : a + b ,nums)

print(reduc)


