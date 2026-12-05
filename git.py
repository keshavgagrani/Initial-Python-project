# name = print('Keshav Gagrani')
# age = print(22)
# college_rollno = print('23EARCS073')

# name = "Keshav"
# age = 22

# print("My name is", name)
# print("My age is", age)

# dict = {
#     "name": "Keshav",   
#     "age": 22,
#     "college_rollno": "23EARCS073"  
# }
# print(dict)

#Creating Dict

stock_prices = {
    'company' : 'QRST',
    'price' : 230
}
type(stock_prices)
print(stock_prices)

#Dict Operations
#Add new element
stock_prices['EDIDTA'] = 14548

stock_prices['Put Option'] = 'Buy'

print(stock_prices)

daily_prices = {
    'company' : 'QRSTXYZ '
}
print(daily_prices['company'])
print(stock_prices)
print(stock_prices['company'])

stock = {'company' : 'QRST', 'price' : 230,'EDIDTA' : 14548, 'Put Option' : 'Buy'}
stock.values()
print(stock.values())

# Example(type conversion)

stock_prices = {
    'Company': 'Laures',
    'Price': 245
}
values_list = list(stock_prices.values())

print(values_list)

storck = {
    'Company': 'QRST',
    'Price': 230,'EBDITA' : 14548, 'Put Option' : 'Buy'}
stock.clear()
print(stock)

# Example2
s = "hello Keshav gagrani"

words = s.split()
name = {}

for word in words:
    if word in name:
        name[word] += 1
    else:
        name[word] = 1

print(name)