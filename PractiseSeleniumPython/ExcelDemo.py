import openpyxl

Dict = {}
Book = openpyxl.load_workbook("C:\\Users\\abdul\\OneDrive\\Desktop\\Faizan Learning\\PythonDemo.xlsx")
Sheet = Book.active
cell = Sheet.cell(row=1, column=1)
print(cell.value)
Sheet["A9"].value = "TC8"
print(Sheet["A9"].value )
print(Sheet.max_row)
print(Sheet.max_column)
for i in range (1, Sheet.max_row+1):
    if Sheet.cell(row = i, column = 1).value == "TC5":
        for j in range (1, Sheet.max_column+1):
            Dict [Sheet.cell(row=1, column=j).value] = Sheet.cell(row=i, column=j).value
print(Dict)


