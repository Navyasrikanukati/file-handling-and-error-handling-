

# ## What is `openpyxl`?

# `openpyxl` is a **Python library used to create, read, and update Excel (.xlsx) files**.

# ---

# ## Step 1: Install openpyxl

# Run this in **Command Prompt / Terminal**:

# ```bash
# pip install openpyxl
# ```

# ---

# ## Step 2: Import Workbook

# ```python
# from openpyxl import Workbook
# ```

# 👉 `Workbook` is used to create a new Excel file.

# ---

# ## Step 3: Create Workbook & Sheet

# ```python
# workbook = Workbook()
# sheet = workbook.active
# sheet.title = "MyData"
# ```

# * `Workbook()` → creates a new Excel file
# * `active` → gets the default sheet
# * `title` → renames the sheet

# ---

# ## Step 4: Add Headers

# ```python
# sheet['A1'] = 'Name'
# sheet['B1'] = 'Age'
# sheet['C1'] = 'City'
# ```

# This creates column headings in Excel.

# ---

# ## Step 5: Data to Insert

# ```python
# data = [
#     ['Ram', 30, 'HYD'],
#     ['Sam', 25, 'VSKP'],
#     ['Tam', 35, 'SKML']
# ]
# ```

# This is normal Python list data.

# ---

# ## Step 6: Insert Data into Excel

# ```python
# row = 2
# for person in data:
#     sheet.cell(row=row, column=1, value=person[0])
#     sheet.cell(row=row, column=2, value=person[1])
#     sheet.cell(row=row, column=3, value=person[2])
#     row += 1
# ```

# 👉 Inserts each row into Excel starting from row 2.

# ---

# ## Step 7: Save the Excel File

# ```python
# workbook.save("MyData.xlsx")
# ```

# ✔ Excel file will be created in the same folder.

# ---

# ## ✅ COMPLETE WORKING PROGRAM

# ```python
# from openpyxl import Workbook

# workbook = Workbook()
# sheet = workbook.active
# sheet.title = "MyData"

# sheet['A1'] = 'Name'
# sheet['B1'] = 'Age'
# sheet['C1'] = 'City'

# data = [
#     ['Ram', 30, 'HYD'],
#     ['Sam', 25, 'VSKP'],
#     ['Tam', 35, 'SKML']
# ]

# row = 2
# for person in data:
#     sheet.cell(row=row, column=1, value=person[0])
#     sheet.cell(row=row, column=2, value=person[1])
#     sheet.cell(row=row, column=3, value=person[2])
#     row += 1

# workbook.save("MyData.xlsx")
# print("Excel file created successfully!")
# ```

# ---

# ## Output

# 📁 **MyData.xlsx**

# ```
# Name   Age   City
# Ram    30    HYD
# Sam    25    VSKP
# Tam    35    SKML

########################################
from openpyxl import Workbook
workbook = Workbook()
sheet=workbook.active
sheet.title="stdData"

sheet["A1"]='ID'
sheet["B1"]="Name"
sheet["c1"]="course"
sheet["D1"]="city"
data=[
    [1,"navya","pfs","benguluru"],
    [2,"sri",'jfs','viza'],
    [3,"pandu","da","hyd"],
    [4,"amurutha","ds","mum"]
]

for row in data:
    sheet.append(row)

workbook.save("DataEntry.xlsx")
import os
if os.path.exists("DataEntry.xlsx"):
    print("yed,the file is created successfully")
else:
    print("not avauable") 
