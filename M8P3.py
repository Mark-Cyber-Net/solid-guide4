# -*- coding: utf-8 -*-
"""
Created on Thu Jun 11 13:39:34 2026

@author: MarkO
"""

# Initialize variable to keep track of total bonuses paid
total_bonuses = 0

# Print header for ouput display
print(f"{'Last Name':<12}{'Salary':<12}{'Bonus':<12}")
print("-" * 40)

# Open text file in read mode ('r')
with open("employees.txt", "r") as file:
    while True:
        # Read first line (Employee Name)
        name_line = file.readline()
        
        # If name_line empty, end of file
        if not name_line:
            break
        
        # Read next line (Salary)
        salary_line = file.readline()
        
        # Clean up and convert data types
        last_name = name_line.strip()
        salary = float(salary_line.strip())
        
        # Determine bonus rate based on assignment
        if salary >= 100000.00:
            bonus_rate = 0.20 # 20%
        elif salary >= 50000.00:
            bonus_rate = 0.15 # 15%
        else:
            bonus_rate = 0.10 # 10%
            
        # Calculate individual bonus
        bonus = salary * bonus_rate
            
        # Add current bonus to running grand total
        total_bonuses += bonus
            
        # Display details for current employee
        # :<12 left-aligns text, :.2f formats 2 decimal places
        print(f"{last_name:<12} ${salary:<11.2f} ${bonus:<11.2f}")
            
        # When loop finishes, display final sum of all bonuses
    print("-" * 40)
    print(f"Total Bonuses Paid Out: ${total_bonuses:,.2f}")