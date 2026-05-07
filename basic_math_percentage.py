# Question 1: Discount Calculator
# Dicount amount = (discount %/100) * original price
# Program to calculate discount and final price

# Ask the user to enter the original price
original_price = float(input("Enter the original price: "))

# Ask the user to enter the discount percentage
discount_percentage = float(input("Enter the discount percentage: "))

# Calculate the discount amount
discount_amount = (discount_percentage / 100) * original_price

# Calculate the final price after discount
final_price = original_price - discount_amount

# Display the results
print("Discount Amount =", discount_amount)
print("Final Price =", final_price)


# Question 2: Exam Percentage and Grade
# % = (marks obtained/ total marks) * 100
# Program to calculate exam percentage and grade
# Ask the user to enter marks obtained
marks_obtained = float(input("Enter marks obtained: "))

# Ask the user to enter total marks
total_marks = float(input("Enter total marks: "))

# Calculate percentage
percentage = (marks_obtained / total_marks) * 100

# Display percentage
print("Percentage =", percentage)

# Determine the grade
if percentage >= 75:
    print("Grade: Distinction")

elif percentage >= 60:
    print("Grade: Merit")

elif percentage >= 50:
    print("Grade: Pass")

else:
    print("Grade: Fail")

#Question 3: Salary Increase
# Program to calculate salary increase

# Ask the user to enter current salary
current_salary = float(input("Enter current salary: "))

# Ask the user to enter percentage increase
percentage_increase = float(input("Enter percentage increase: "))

# Calculate the increase amount
increase_amount = (percentage_increase / 100) * current_salary

# Calculate the new salary
new_salary = current_salary + increase_amount

# Display the results
print("Increase Amount =", increase_amount)
print("New Salary =", new_salary)   


#Question 4: Profit Percentage 
# Program to calculate profit or loss percentage
# Ask the user to enter cost price
cost_price = float(input("Enter the cost price: "))

# Ask the user to enter selling price
selling_price = float(input("Enter the selling price: "))

# Check if there is a profit
if selling_price > cost_price:
# Calculate profit
    profit = selling_price - cost_price

# Calculate profit percentage
    profit_percentage = (profit / cost_price) * 100
# Display results
    print("Profit =", profit)
    print("Profit Percentage =", profit_percentage)
# Check if there is a loss
elif cost_price > selling_price:
# Calculate loss
    loss = cost_price - selling_price
# Calculate loss percentage
    loss_percentage = (loss / cost_price) * 100
# Display results
    print("Loss =", loss)
    print("Loss Percentage =", loss_percentage)
# If both prices are equal
else:
    print("No profit and no loss")