import os
import sys
import pandas as pd

PRODUCT_NAMES = r"c:\Users\PATEL YUG\Desktop\PDEU\Sem 5\Python\23BCP242\Lab4\product_names.csv"
SALES_DIRECTORY = r"C:\Users\PATEL YUG\Desktop\PDEU\Sem 5\Python\23BCP242\Lab4\Sales"

products = {}
sales_data={}
total_months=0

def load_products(file_path):
    try:
        df = pd.read_csv(file_path)

        for _ , row in df.iterrows():
            products[row["Product ID"]] = row["Product Name"]
    
    except FileNotFoundError:
        sys.exit(f"[ERROR] Product data file '{file_path}' not found.")
    except Exception as e:
        sys.exit(f"[ERROR] Problem reading Products data: {e}")

def read_sales_files(directory):

    global total_months

    try:
        for root, dirs, files in os.walk(directory):
            for filename in files:
                if filename.endswith(".csv"):
                    filepath = os.path.join(root, filename)
            
                    df = pd.read_csv(filepath)
                    
                    for _, row in df.iterrows():
                        product_id=row["Product ID"]
                        quantity=row["Quantity sold"]

                        if product_id in sales_data:
                            sales_data[product_id]+=quantity
                        else:
                            sales_data[product_id] = quantity
                    total_months+=1
            
    except Exception as e:
        sys.exit(f"[ERROR] Problem reading Sales data: {e}")


def main():
    load_products(PRODUCT_NAMES)
    read_sales_files(SALES_DIRECTORY)
    print("\nSales Dictionary (Product ID → Total Quantity Sold):")
    print(sales_data)
    print(f"Total Months: {total_months}")

if __name__ == "__main__":
    main()
