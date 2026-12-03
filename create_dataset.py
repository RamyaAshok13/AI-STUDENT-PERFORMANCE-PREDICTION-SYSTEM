import pandas as pd

data = {
    "Student_ID": [1,2,3,4,5,6,7,8,9,10],
    "Name": ["Asha","Bala","Cathy","Deepak","Esha","Farhan","Gowri","Hari","Isha","John"],
    "Department": ["CSE","ECE","IT","CSE","MECH","ECE","IT","CSE","MECH","CSE"],
    "Year": [1,2,3,4,2,3,1,4,3,2],
    "Semester": [1,3,5,7,3,5,1,7,5,3],
    "Age": [18,19,20,21,19,20,18,21,20,19],
    "Gender": ["Female","Male","Female","Male","Female","Male","Female","Male","Female","Male"],
    "Attendance": [95,80,75,90,85,70,92,88,78,96],
    "Assignment_Score": [90,75,70,85,80,65,88,82,72,95],
    "Internal_Marks": [92,78,72,88,82,68,90,85,75,96],
    "Practical_Marks": [94,80,75,90,85,70,92,88,78,95],
    "Previous_GPA": [9.2,7.8,7.2,8.8,8.0,6.8,9.0,8.5,7.5,9.5],
    "Study_Hours": [5,3,2,4,3,2,5,4,3,6],
    "Internet_Access": ["Yes","Yes","No","Yes","Yes","No","Yes","Yes","No","Yes"],
    "Family_Support": ["Yes","No","Yes","Yes","No","No","Yes","Yes","No","Yes"],
    "Final_Grade": ["A","B","C","A","B","D","A","B","C","A"]
}

df = pd.DataFrame(data)

df.to_csv("dataset.csv", index=False)

print("Dataset created successfully!")