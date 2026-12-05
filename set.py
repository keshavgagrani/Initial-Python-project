# companies ={'Google': 'GOOGL', 'Apple': 'AAPL', 'Microsoft': 'MSFT', 'Amazon': 'AMZN', 'Facebook': 'FB', 'Tesla': 'TSLA', 'Netflix': 'NFLX', 'Nvidia': 'NVDA', 'Intel': 'INTC', 'IBM': 'IBM'}
# print(type(companies))

# type conversion
list1 = [12, 45, 65, 87, 98, 65]

t = tuple(list1)

print(t)
print(type(t))

s = set()

print(s)
print(type(s))


# len , min ,max


prices = {12, 45, 65, 87, 98, 65}
print(len(prices))
print(max(prices))
print(min(prices))

stock = {'AAPL',"MSFT","GOOGL","AMZN","FB","TSLA","NFLX","NVDA","INTC","IBM"}
print(max(stock))
print(min(stock))


# remove
s = {10, 20, 30}
s.remove(20)

print(s)

# ADD
s = {10, 20, 30}
s.add(40)

print(s)

# Dicard
s = {10, 20, 30}
s.discard(40)

print(s)
s.pop()
del prices

old_prices = {12, 45, 65, 87, 98, 65}
new_prices = {100, 200, 300, 12,45,87}
print(old_prices.union(new_prices))
print(old_prices.intersection(new_prices))