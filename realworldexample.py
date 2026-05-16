# =========================================================
#         ALL PYTHON OPERATORS - ONE REAL WORLD PROJECT
# =========================================================
# PROJECT : SMART MALL SYSTEM
#
# In this project we will use:
# ✔ Arithmetic Operators
# ✔ Assignment Operators
# ✔ Comparison Operators
# ✔ Logical Operators
# ✔ Identity Operators
# ✔ Membership Operators
# ✔ Bitwise Operators
# ✔ Operator Precedence
#
# =========================================================

print("\n===================================")
print("      WELCOME TO SMART MALL")
print("===================================")

# =========================================================
# CUSTOMER DETAILS
# =========================================================

customer_name = input("Enter Customer Name : ")
age = int(input("Enter Your Age : "))

print("\nHello", customer_name)

# =========================================================
# PRODUCTS
# =========================================================

print("\n========= PRODUCTS =========")

mobile = 25000
headphone = 3000
watch = 5000

print("1. Mobile    =", mobile)
print("2. Headphone =", headphone)
print("3. Watch     =", watch)

# =========================================================
# ARITHMETIC OPERATORS
# =========================================================

print("\n========= ARITHMETIC OPERATORS =========")

# Addition
total = mobile + headphone + watch
print("Total Amount :", total)

# Subtraction
discount = 4000
after_discount = total - discount
print("After Discount :", after_discount)

# Multiplication
gift_points = 10 * 5
print("Gift Points :", gift_points)

# Division
emi = after_discount / 12
print("12 Month EMI :", emi)

# Floor Division
mini_emi = after_discount // 12
print("Rounded EMI :", mini_emi)

# Modulus
remaining = after_discount % 12
print("Remaining Amount :", remaining)

# Power
reward = 2 ** 4
print("Reward Multiplier :", reward)

# =========================================================
# ASSIGNMENT OPERATORS
# =========================================================

print("\n========= ASSIGNMENT OPERATORS =========")

wallet = 50000
print("Original Wallet Balance :", wallet)

wallet -= after_discount
print("After Shopping :", wallet)

wallet += 2000
print("Cashback Added :", wallet)

wallet *= 2
print("Money Doubled By Investment :", wallet)

wallet /= 4
print("Quarter Amount :", wallet)

# =========================================================
# COMPARISON OPERATORS
# =========================================================

print("\n========= COMPARISON OPERATORS =========")

print("Is Bill Greater Than 10000 ?", after_discount > 10000)

print("Is Bill Less Than 5000 ?", after_discount < 5000)

print("Is Bill Equal To 29000 ?", after_discount == 29000)

print("Is Bill Not Equal To 10000 ?", after_discount != 10000)

print("Eligible For Premium ?", after_discount >= 20000)

print("Too Small Shopping ?", after_discount <= 1000)

# =========================================================
# LOGICAL OPERATORS
# =========================================================

print("\n========= LOGICAL OPERATORS =========")

member = input("Are You Mall Member? (yes/no): ")
coupon = input("Do You Have Coupon? (yes/no): ")

# AND
if member == "yes" and coupon == "yes":
    print("Extra 20% Discount Applied")

# OR
if member == "yes" or coupon == "yes":
    print("You Got Free Parking")

# NOT
if not(age < 18):
    print("Adult Customer")
else:
    print("Minor Customer")

# =========================================================
# MEMBERSHIP OPERATORS
# =========================================================

print("\n========= MEMBERSHIP OPERATORS =========")

mall_products = ["mobile", "watch", "headphone", "laptop"]

search = input("Search Product : ")

if search in mall_products:
    print(search, "Available In Mall")
else:
    print(search, "Not Available")

# not in
if "tv" not in mall_products:
    print("TV Section Currently Empty")

# =========================================================
# IDENTITY OPERATORS
# =========================================================

print("\n========= IDENTITY OPERATORS =========")

cart1 = ["mobile", "watch"]
cart2 = ["mobile", "watch"]

cart3 = cart1

# Same memory?
print("cart1 is cart3 :", cart1 is cart3)

# Different memory?
print("cart1 is cart2 :", cart1 is cart2)

# Not same object?
print("cart1 is not cart2 :", cart1 is not cart2)

# =========================================================
# BITWISE OPERATORS
# =========================================================

print("\n========= BITWISE OPERATORS =========")

camera = 1
alarm = 0

# AND
print("Camera & Alarm :", camera & alarm)

# OR
print("Camera | Alarm :", camera | alarm)

# XOR
print("Camera ^ Alarm :", camera ^ alarm)

# NOT
print("~Camera :", ~camera)

# Left Shift
print("Camera << 1 :", camera << 1)

# Right Shift
print("4 >> 1 :", 4 >> 1)

# =========================================================
# OPERATOR PRECEDENCE
# =========================================================

print("\n========= OPERATOR PRECEDENCE =========")

result1 = 10 + 5 * 2
print("10 + 5 * 2 =", result1)

result2 = (10 + 5) * 2
print("(10 + 5) * 2 =", result2)

# =========================================================
# FINAL BILL SYSTEM
# =========================================================

print("\n========= FINAL BILL =========")

gst = after_discount * 18 / 100

final_bill = after_discount + gst

print("GST :", gst)

print("Final Bill :", final_bill)

# =========================================================
# VIP CHECK
# =========================================================

print("\n========= VIP CHECK =========")

if final_bill >= 30000:
    print("VIP CUSTOMER")
else:
    print("Regular Customer")

# =========================================================
# BONUS REAL WORLD FEATURES
# =========================================================

print("\n========= BONUS FEATURES =========")

# Even/Odd Bill
if int(final_bill) % 2 == 0:
    print("Even Final Bill")
else:
    print("Odd Final Bill")

# Lucky Number
lucky = int(input("Enter Lucky Number : "))

if lucky == 7:
    print("Congratulations! You Won Gift Voucher")
else:
    print("Better Luck Next Time")

# =========================================================
# SUMMARY
# =========================================================

print("\n===================================")
print("            SUMMARY")
print("===================================")

print("Customer Name :", customer_name)
print("Final Wallet Balance :", wallet)
print("Final Shopping Bill :", final_bill)

print("\nThank You For Visiting Smart Mall")
print("===================================")