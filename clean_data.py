import pandas as pd
import os

# ===== CUSTOMERS DATA CLEANING =====

df = pd.read_csv("messy/customers_messy.csv")

print("Before Cleaning:", len(df))

df = df.drop_duplicates()

df["email"] = df["email"].fillna("Not Provided")

df["area"] = df["area"].str.strip().str.title()

df["city"] = df["city"].str.strip().str.title()

df["city"] = df["city"].replace("Khi", "Karachi")

os.makedirs("cleaned_output", exist_ok=True)

df.to_csv("cleaned_output/customers_cleaned.csv", index=False)

print("After Cleaning:", len(df))

print("Missing Values:")
print(df.isnull().sum())

print("Data Saved Successfully!")

# ===== BOOKINGS DATA CLEANING =====

bookings = pd.read_csv("messy/bookings_messy.csv")

print("Bookings Before:", len(bookings))

bookings = bookings.drop_duplicates()

bookings["area"] = bookings["area"].str.strip().str.title()

bookings["status"] = bookings["status"].str.strip().str.title()

bookings["booked_at"] = pd.to_datetime(bookings["booked_at"], errors="coerce", dayfirst=True)

bookings["quoted_price_pkr"] = pd.to_numeric(bookings["quoted_price_pkr"], errors="coerce")

bookings.loc[bookings["quoted_price_pkr"] < 0, "quoted_price_pkr"] = None

bookings.loc[bookings["quoted_price_pkr"] > 100000, "quoted_price_pkr"] = None

bookings["quoted_price_pkr"] = bookings["quoted_price_pkr"].fillna(bookings["quoted_price_pkr"].median())

bookings.to_csv("cleaned_output/bookings_cleaned.csv", index=False)

print("Bookings After:", len(bookings))

# ===== PAYMENTS DATA CLEANING =====

payments = pd.read_csv("messy/payments_messy.csv")

payments = payments.drop_duplicates()

payments["method"] = payments["method"].str.strip()

payments["method"] = payments["method"].replace("jazz cash", "JazzCash")

payments["amount_pkr"] = payments["amount_pkr"].astype(str).str.replace(" PKR", "", regex=False)

payments["amount_pkr"] = pd.to_numeric(payments["amount_pkr"], errors="coerce")

payments.to_csv("cleaned_output/payments_cleaned.csv", index=False)

print("Payments Cleaned:", len(payments))
print("All Files Saved Successfully!")

# ===== CLEANING REPORT =====

report = open("cleaned_output/cleaning_report.txt", "w")

report.write("SAHULAT DATA CLEANING REPORT\n")
report.write("Customers Cleaned: " + str(len(df)) + "\n")
report.write("Bookings Cleaned: " + str(len(bookings)) + "\n")
report.write("Payments Cleaned: " + str(len(payments)) + "\n")

report.close()

print("Report Created Successfully!")

# ===== DATA VISUALIZATION =====
import matplotlib.pyplot as plt

names = ["Customers", "Bookings", "Payments"]
values = [len(df), len(bookings), len(payments)]

plt.bar(names, values)

plt.title("Sahulat Data Cleaning")
plt.xlabel("Data Type")
plt.ylabel("Total Records")

plt.show()

plt.bar(["Customers", "Bookings"], [len(df), len(bookings)])
plt.title("Customers and Bookings")
plt.xlabel("Data Type")
plt.ylabel("Total Records")
plt.show()

plt.bar(["Payments"], [len(payments)])
plt.title("Total Payments Records")
plt.xlabel("Data Type")
plt.ylabel("Total Records")
plt.show()