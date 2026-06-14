# -*- coding: utf-8 -*-
"""
Created on Thu Jun 11 14:31:56 2026

@author: MarkO
"""

import os

# Set up dynamic file path so Spyder never loses it
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "items.txt")

# Initialize tracking counters
total_extended_price = 0.0
order_count = 0

# Print table headers
print(f"{'Item':<12}{'Quantity':<10}{'Price':<10}{'Extended Price':<15}")
print("-" * 52)

# Open and process text file
with open(file_path, "r") as file:
    while True:
        # 1. Read first line (Item Name)
        item_line = file.readline()
        
        # If item line is empty, end of file
        if not item_line:
            break
        
        # 2. Read next two lines (Quantity and Price)
        quantity_line = file.readline()
        price_line = file.readline()
        
        # Clean up and convert to data types
        item_name = item_line.strip()
        quantity = int(quantity_line.strip())
        price = float(price_line.strip())
        
        # Compute extended price for specific item row
        extended_price = quantity * price
        
        # Update running variables
        total_extended_price += extended_price
        order_count += 1
        
        # Display formatted row for item
        print(f"{item_name:<12}{quantity:<10}${price:<9.2f}${extended_price:<14.2f}")
        
# --- OUTSIDE THE LOOP ---
print("-" * 52)

# Prevent crashing with division-by-zero error if file empty
if order_count > 0:
    average_order = total_extended_price / order_count
else:
    average_order = 0.0
    
# Display final summary totals
print(f"Total of Extended Prices: ${total_extended_price:,.2f}")
print(f"Total Number of Orders: {order_count}")
print(f"Average Order Value: ${average_order:,.2f}")