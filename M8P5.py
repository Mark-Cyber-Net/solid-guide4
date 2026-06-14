# -*- coding: utf-8 -*-
"""
Created on Thu Jun 11 14:59:09 2026

@author: MarkO
"""

import os

# Set up dynamic file path so Spyder automatically finds it
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "students.txt")

# Initialize tracking accumulators
total_tuition_owed = 0.0
student_count = 0

# Print table headers for display output
print(f"{'Last Name':<15}{'Credits':<10}{'Tuition Owed':<12}")
print("-" * 40)

# Open & process text file
with open(file_path, "r") as file:
    while True:
        # 1. Read first line
        name_line = file.readline()
        
        # If name line empty, end of text
        if not name_line:
            break
        
        # 2. Read next 2 lines
        district_line = file.readline()
        credits_line = file.readline()
        
        # Clean up and convert data
        last_name = name_line.strip()
        district_code = district_line.strip().upper()
        credits_taken = int(credits_line.strip())
        
        # Find cost per credit based upon district code
        if district_code == "I":
            cost_per_credit = 250.00
        else:
            cost_per_credit = 500.00
            
        # Calculate tuition owed
        tuition_owed = credits_taken * cost_per_credit
        
        # Update running variables
        total_tuition_owed += tuition_owed
        student_count += 1
        
        # Display fields: last name, credits taken, tuition owed
        print(f"{last_name:<15}{credits_taken:<10}${tuition_owed:<11.2f}")
        
# --- OUTSIDE LOOP ---
print("-" * 40)
print(f"Total Tuition Owed: ${total_tuition_owed:,.2f}")
print(f"Total Students: {student_count}")