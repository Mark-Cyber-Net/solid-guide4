# -*- coding: utf-8 -*-
"""
Created on Thu Jun 11 15:22:03 2026

@author: MarkO
"""

# Initialize counter to track how many students enter data
student_count = 0

# 1. Primer Prompt: Ask user before loop starts
# .strip().capitalize()
run_program = input("Do you want to do this program? (Yes to continue): ").strip().capitalize()

# Loop condition based on students response
while run_program == "Yes":
    print("\n--- Enter Student Data ---")
    
    # Prompt user for data input
    last_name = input("Enter student last name: ").strip()
    score1 = float(input("Enter first exam score: "))
    score2 = float(input("Enter second exam score: "))
    
    # Calculate average exam score
    average_score = (score1 + score2) / 2
    
    # Increment student counter
    student_count += 1
    
    # Display Results for student
    print(f"Student: {last_name} | Average Score: {average_score:.2f}")
    print("-" * 30)
    
    # 3. Sentinel Prompt: last statement in loop
    # updates 'run_program' variable to re-evaluate condition
    run_program = input("Do you want to enter data for another student? (Yes to continue): ").strip().capitalize()
    
# --- OUTSIDE LOOP ---
print("\n" + "=" * 40)
print(f"Program stopped. Total number of students entered: {student_count}")
print("=" * 40)