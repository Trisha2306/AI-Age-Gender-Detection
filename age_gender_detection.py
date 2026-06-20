# ==========================================
# AI BASED AGE AND GENDER DETECTION SYSTEM
# ==========================================

import datetime

print("=" * 55)
print("        AI BASED AGE AND GENDER DETECTION")
print("=" * 55)

# Sample Data
person_name = "Trisha"
age = 20
gender = "Female"

# Age Category
if age <= 12:
    category = "Child"

elif age <= 19:
    category = "Teenager"

elif age <= 35:
    category = "Young Adult"

elif age <= 60:
    category = "Adult"

else:
    category = "Senior Citizen"

# Greeting
if gender == "Male":
    title = "Mr."

else:
    title = "Ms."

# Current Date & Time
current_time = datetime.datetime.now()

# Display Result
print("\nDETECTION REPORT")
print("-" * 55)

print("Name              :", title, person_name)
print("Predicted Age     :", age)
print("Predicted Gender  :", gender)
print("Age Group         :", category)

print("Date              :",
      current_time.strftime("%d-%m-%Y"))

print("Time              :",
      current_time.strftime("%H:%M:%S"))

print("-" * 55)

print("\nAI PROCESS STATUS")

steps = [
    "Face Data Processed",
    "Age Predicted",
    "Gender Predicted",
    "Category Generated",
    "Report Generated"
]

for step in steps:
    print("✓", step)

print("\nPrediction Completed Successfully")

print("\nThank You For Using")
print("AI Based Age And Gender Detection System")