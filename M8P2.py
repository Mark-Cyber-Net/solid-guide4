# -*- coding: utf-8 -*-
"""
Created on Thu Jun 11 13:31:40 2026

@author: MarkO
"""

# 1. Input values and convert to integers
start = int(input("Enter the start value: "))
stop = int(input("Enter the stop value: "))
increment = int(input("Enter the increment value: "))

# 2. Initialize a counter variabe with start value
current_value = start

# 3. Loop runs while current_value less than or equal to stop value
while current_value <= stop:
    print(current_value)
    
    # 4. Increase current value by user increment
    current_value += increment