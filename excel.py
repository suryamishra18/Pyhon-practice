import openpyxl

wb=openpyxl.Workbook()
sheet=wb.active

sheet.append(["client","amount","gig type"])
sheet.append(["john deo",100,"Web"])

wb.save("orders.xlsx")
