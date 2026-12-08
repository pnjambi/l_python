# ------------------- Building Mama Mboga Shop Assistant Program --------------------
shop_name = 'Mama Linda Kiosk'
print(f'Welcome to {shop_name}')

# Products
sukuma, tomatoes, onions   = 20, 10, 15
print(f'Sukuma: KES {sukuma}')
print(f'Tomatoes: KES {tomatoes}')
print(f'Onions: KES {onions}')

# taking input
customer_name = input('What is your Name? ')
print(f'Karibu, {customer_name}!')

total = 0

while True:
    Item_selection = input(
        'What would you like to buy? Type done to finish: '
    ).strip().lower()

    if Item_selection == 'done':
        break

    if Item_selection == 'sukuma':
        price = sukuma
    elif Item_selection == 'tomatoes':
        price = tomatoes
    elif Item_selection == 'onions':
        price = onions
    else:
        print('That item is not available.')
        continue

    item_quantity = int(input('How many? '))

    if item_quantity <= 0:
        print('Please enter a quantity greater than zero.')
        continue

    total = total + (price * item_quantity)

print(f'Your total is KES {total:,.2f}')
