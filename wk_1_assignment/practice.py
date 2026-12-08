# -------------- Section B: Arithmetic Operators -------------

# 5. A boda boda trip costs KES 150. Work out the cost of 3 trips.
boda_trip = 150
cost_3_trips = boda_trip * 3
print('Three trips costs:', cost_3_trips)

# 6.  Four friends share a KES 2,350 bill
friends = 4
friends_bill = 2350
# each person's share
per_person = friends_bill / friends
print('Bill per person is:',per_person)

# Times it is divisible
bill_floor = friends_bill // 587
print('Divisibility whole number:',bill_floor)

#  modulus -  shillings left over.
bill_reminder= friends_bill % 4
print('Decimal part:',bill_reminder)

# A hotel packs 47 chapatis in bags of 6
chapatis = 47
per_bag = 6
full_bags = chapatis // per_bag
print('Full bags of chapatis:',full_bags)

left_chapatis = chapatis % per_bag
print('Chapatis remaining:',left_chapatis)

# 8. You save KES 1,000 at 10% interest a year
saved_amount = 1000
interest_rate = 0.1

savings_3_years = saved_amount * ((1 + interest_rate) ** 3)
print('Three years saving:',round(savings_3_years), 2)

# 135 minutes. Convert this to hours and minutes
total_minutes = 135
hour_1 = 60

hours = total_minutes // hour_1
print('total hours:',hours)
minutes = total_minutes % hour_1
print('total minutes:',minutes)

# 
basic_math_1 = 10 + 4 * 2 ** 2
print('without brackets:', basic_math_1)

# The output is different because arithmetic calculations follows BODMAS
# Thus, what is inside the brackets (10+4) is calculated first
basic_math_2 = (10 + 4) * 2 ** 2
print('with brackets:', basic_math_2)

# ---------------- Section C: String methods --------------------------
# Clean name to Kamau Wanjiru
name = " kAMAU wanjiru "
name_clean = name.strip().title()
print('cleaned name:', name_clean)

# email to lowercare
email = "Amina.Otieno@LuxDevHQ.com"
email_clean = email.lower()
print('cleaned email:', email_clean)

email_ends = email.endswith('.com')
print('check email ends with:', email_ends)

user_name = email.find('@')
user_name = email[:12]
print('user name part:', user_name)

# 13. String functions
sentence = "python is fun and python is powerful"
python_count = sentence.count('python') # Counts how many times python appears.
print('how many times python appear:', python_count) 
# Replace python with Python
python_cap = sentence.replace('python', 'Python')
print('capitilize python:', python_cap)

#Split the sentence into words
sentence_split = sentence.split()
print('Words:', sentence_split)
# print how many words there are.
word_count = len(sentence_split)
print('number of workds:', word_count)

#Remove the spaces
phone = "0712 345 678"
phone_no_spaces = phone.replace(' ', '')
print('spaces remmoved: ', phone_no_spaces)

# is all digits?
is_digits = phone_no_spaces.isdigit()
print('Is sigits:', is_digits)

# change it to the format +254712345678
ke_number = phone_no_spaces.replace('0', '+254')
print('Kenyan number:', ke_number)

# Join into data-engineering-cohort-9
track = ["data", "engineering", "cohort", "9"]
separator = '-'
formatted_track = separator.join(track)
print('Joined track:', formatted_track)

# -------------- Section D: Mini project – M-Pesa message reader ---------
message = '''QK7H2X9 Confirmed. 
Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. 
New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00. '''

# Extract the transaction code
transaction_code = message[:7]
print('Code: ', transaction_code)

# extract amount sent and in number
amt_sent = message[23:28]
amount = float(amt_sent.replace(',', ''))
print(f'Amount: KES {amount}')

# recipient's name in title case: John Kamau
recipient_name = message[39:50]
recipient_cleaned = recipient_name.strip().title()
print('Sent to:', recipient_cleaned)

#transaction cost
transaction_cost = message[142:147]
transaction_cost = float(transaction_cost)
print(f'Cost: KES {transaction_cost:.2f}')


#balance
balance = float(message[111:119].replace(',',''))
print(f'After: KES {balance:,.2f}')

print(type(amount), type(transaction_cost), type(balance))

#Amount before
amt_before = amount + transaction_cost + balance
print(f'Before: KES {amt_before:,.2f}')

# Bonus
m_pesa_message = input("Copy paste the M-pesa message here: ").strip()
print('-' *10)
# transaction code
code = m_pesa_message.split()[0]
print('Code: ', code)

# amount sent
amt_sent = m_pesa_message.split('Ksh', 1)[1].split(' sent to', 1)[0]
amount = float(amt_sent.replace(',', ''))
print(f'Amount: KES {amount:.2f}')

# recipient's name 
recipient_name = (m_pesa_message.split('sent to ', 1)[1].split(' on ', 1)[0])
sent_to = recipient_name.rsplit(' ', 1)[0]
print('Sent to:', sent_to)

#transaction cost
transaction_cost = m_pesa_message.split('Transaction cost, Ksh', 1)[1].split('. ',1)[0]
cost = float(transaction_cost.replace(',',''))
print(f'Cost: KES {cost:.2f}')

#balance
balance = m_pesa_message.split('New M-PESA balance is Ksh', 1)[1].split('. ', 1)[0]
balance = float(balance.replace(',',''))
print(f'After: KES {balance:,.2f}')


#Amount before
amt_before = amount + cost + balance
print(f'Before: KES {amt_before:,.2f}')















