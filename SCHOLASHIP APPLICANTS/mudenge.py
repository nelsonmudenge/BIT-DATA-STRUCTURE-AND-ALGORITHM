from array import array


n = int(input("Enter number of applicants: "))
marks = []
for i in range(n):
    m = int(input(f"Enter mark for applicant {i+1}: "))
    marks.append(m)

total = sum(marks)
avg = total / n
min_val = min(marks)
max_val = max(marks)

print("\n--- Scholarship Applicants Report (Integer) ---")
print(f"Total Marks: {total}")
print(f"Average Marks: {avg:.2f}")
print(f"Minimum Mark: {min_val}")
print(f"Maximum Mark: {max_val}")


report = f"\nThere are {n} applicants in total.\n"
report+=f"The total marks are {total}.\n"
report += f"The average score is {avg:.2f}."
print(report)

print("\n ------------------Give the Status threshold (If is above or Bellow) -------------- \n")

threshold = int(input("\nEnter threshold value: "))
if avg > threshold and max_val > threshold:
    print("Status: Above Standard")
else:
    print("Status: Below Standard")

print("\n ------------------Add and remove and sort the list -------------- \n")
print("\nOriginal List of Marks:", marks)
new_mark = int(input("Enter new applicant mark to add: "))
marks.append(new_mark)


remove_val = int(input("Enter a mark to remove from list: "))
if remove_val in marks:
    marks.remove(remove_val)
    
marks.sort()
print("Updated & Sorted List of Marks:", marks)




print("\n --- The dictonary ----\n")
records = []
n = int(input("How many applicants to enter? "))

# Create applicant records
for i in range(n):
    rec_id = int(input(f"\nEnter id for applicant {i+1}: "))
    rec_name = input("Enter name: ")
    rec_val = int(input("Enter value (mark): "))
    records.append({"id": rec_id, "name": rec_name, "value": rec_val})

print("\nOriginal Records:", records)

# ----- Update -----
update_id = int(input("\nEnter the id of applicant you want to update: "))
for rec in records:
    if rec["id"] == update_id:
        new_val = int(input("Enter new value (mark): "))
        rec["value"] = new_val
        print("Record updated:", rec)
        break
else:
    print("No record found with that id!")

# ----- Delete -----
delete_id = int(input("\nEnter the id of applicant you want to delete: "))
for rec in records:
    if rec["id"] == delete_id:
        records.remove(rec)
        print("Record deleted.")
        break
else:
    print("No record found with that id!")
    
total_val = sum(r["value"] for r in records)
print("\nFinal Records:", records)
print("Total Value from Records:", total_val)







# records = []
# for i in range(3):
#     rec_id = int(input(f"\nEnter id for applicant {i+1}: "))
#     rec_name = input("Enter name: ")
#     rec_val = int(input("Enter value (mark): "))
#     records.append({"id": rec_id, "name": rec_name, "value": rec_val})

# records[0]["value"] += 5  

# if len(\z) > 1:
#     del records[1]
    
# total_val = sum(r["value"] for r in records)

# print("\nFinal Records:", records)
# print("Total Value from Records:", total_val)