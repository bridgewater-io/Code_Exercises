hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]

prices = [30, 25, 40, 20, 20, 35, 50, 35]

last_week = [2, 3, 5, 8, 4, 4, 6, 2]

# Block 1: Summing and finding the average price of a haircut

# Step 1: An empty variable to hold the sum of all haircut prices
total_price = 0 

# Step 2: Summing all price elements in the list
for price in prices: 
  total_price += price

# Step 3: Performing basic division to get an average price, using len() to count the total number to divide by
average_price = total_price / len(prices)

# Step 4: Outputting the average price
print(f"Average Haircut Price: ${average_price:.2f}")

# Step 5: Creating a list comprehension to lower the average cost by $5
new_prices = [price - 5 for price in prices]

# Step 6: Outputting the new average price
print(f"The new prices that go into effect: {new_prices}")

# Block 2: Finding revenue for the past week

# Step 7: Creating a zero valued variable to hold our arithmetic
total_revenue = 0 

# Step 8: Looping through the hairstyles list creating integers instead of the element encased inside
for i in range(len(hairstyles)):

  # Step 9: Multiplying the index of the price, and how many times that haircut was purchased
  total_revenue = prices[i] * last_week[i] 

# Step 10: Outputting the shops total revenue
print(f"Total Revenue: ${total_revenue:.2f}")

# Step 11: Finding the average daily revenue
average_daily_revenue = total_revenue / 7 # 7 for days in the week
print(f"Average daily revenue: ${average_daily_revenue:.2f}")
  
# Step 12: Building a list comprehension to advertise haircuts under $30
cuts_under_30 = [hairstyles[i] for i in range(len(new_prices)) if new_prices[i] < 30]

print(cuts_under_30)

