# W1D4 EDA - Observations

1. Shape: 20 rows, 7 columns
2. Missing: math=1, python=1, ml_score=1 (5% each)
3. Mean: math 76.84, python 70.05, ml_score 68.31
4. Range: ml_score lowest min 41, highest std 17.38
5. Attendance: True 16 (80%), False 4 (20%)

# EDA Narrative

The dataset contains 20 students with 7 columns: student_id, name, age, math, python, ml_score and attended. Age ranges from 21 to 25 with mean 23. Average scores are math 76.84, python 70.05 and ml_score 68.31. Math is strongest, ML is weakest and has highest variation with std 17.38. Attendance is high, 16 students (80%) True and 4 (20%) False.

Suspicious: math, python and ml_score each have 1 missing value (5%). ML has low minimum 41 vs mean 68, could be outlier or struggling student. Scores spread 40 to 98.

Needs fixing: Fill 3 missing values with median, check attendance vs scores, create average_score feature. After cleaning, data is ready for model training.