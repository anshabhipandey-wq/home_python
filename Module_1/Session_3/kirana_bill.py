# Ques-1
#kirana_bill.py

# customer_name = input("Enter Customer Name: ")
# item_name = input("Enter Item Name: ")
# item_price = float(input("Enter Item Price: "))
# item_quantity = int(input("Enter Item Quantity: "))

# print("Customer:", customer_name)
# print("Item:", item_name)
# print("Quantity:", item_quantity)
# print("Price:", item_price)


# Ques-2:
#kirana_bill.py

# customer_name = input("Enter Customer Name: ")
# item_name = input("Enter Item Name: ")
# item_price = float(input("Enter Item Price: "))
# item_quantity = int(input("Enter Item Quantity: "))

# amount = item_quantity * item_price
# gst = (amount * 5)/100
# total_amount = amount + gst

# print("--------------------------------------")
# print("        Shubham Kirana Store        ")
# print("        Kirana Bill       ")
# print("--------------------------------------")
# print("Customer Name:", customer_name)
# print("Item Name:", item_name)
# print("Item Qty:", str(item_quantity))
# print("Item Price:", str(item_price))
# print("GST Amount:", str(gst))
# print("Item Total Amount:", str(total_amount))
# print("--------------------------------------")


# Ques-3:
# kirana_bill.py

# customer_name = input("Enter Customer Name: ")
# item_name = input("Enter Item Name: ")
# item_price = float(input("Enter Item Price: "))
# item_quantity = int(input("Enter Item Quantity: "))

# amount = item_quantity * item_price
# gst = (amount * 5)/100
# total_amount = amount + gst

# print("--------------------------------------")
# print("\t        Shubham Kirana Store        ")
# print("\t        Kirana Bill       ")
# print("--------------------------------------")
# print("Customer Name:\t", customer_name)
# print("Item Name:\t", item_name)
# print("Item Qty:\t", str(item_quantity))
# print("\n")
# print("Item Price:\t\t", str(item_price))
# print("Item Total Amount:\t", str(amount))
# print("GST Amount:\t\t", str(gst))
# print("Final Total Amount:\t", + total_amount)
# print("--------------------------------------")


#ques-4
#kirana_bill.py

customer_name = input("Enter Customer Name: ")
item_name = input("Enter Item Name: ")
item_price = float(input("Enter Item Price: "))
item_quantity = int(input("Enter Item Quantity: "))

total_amount = (item_price) * item_quantity
# print("Total Amount:", total_amount)

# #amount with GST
amount_gst = (total_amount * 5)/100
# print("Amount with GST:", amount_gst)
finally_total = total_amount + amount_gst
# print("Final Total Amount:", finally_total)

print("--------------------------------------")
print("\t        Shubham Kirana Store        ")
print("\t        Kirana Bill       ")
print("--------------------------------------")
print("Customer Name:\t", customer_name)
print("Item Name:\t", item_name)
print("Item Qty:\t", str(item_quantity))
print("\n")
print("Item Price:\t\t", str(item_price))
print("Item Total Amount:\t", str(total_amount))
print("GST Amount:\t\t", str(amount_gst))
print("Final Total Amount:\t", + finally_total)
print("Whole Rupees: \t\t", + int(finally_total))
print("--------------------------------------")


# Output 1:
# Enter Customer Name: abhishek
# Enter Item Name: Rice
# Enter Item Price: 45.50
# Enter Item Quantity: 4
# --------------------------------------
#                 Shubham Kirana Store        
#                 Kirana Bill       
# --------------------------------------
# Customer Name:   abhishek
# Item Name:       Rice
# Item Qty:        4


# Item Price:              45.5
# Item Total Amount:       182.0
# GST Amount:              9.1
# Final Total Amount:      191.1
# Whole Rupees:            191
# --------------------------------------


#Output 2:
# Enter Customer Name: ansh
# Enter Item Name: Namkeen
# Enter Item Price: 150
# Enter Item Quantity: 2
# --------------------------------------
#                 Shubham Kirana Store        
#                 Kirana Bill       
# --------------------------------------
# Customer Name:   ansh
# Item Name:       Namkeen
# Item Qty:        2


# Item Price:              150.0
# Item Total Amount:       300.0
# GST Amount:              15.0
# Final Total Amount:      315.0
# Whole Rupees:            315
# --------------------------------------