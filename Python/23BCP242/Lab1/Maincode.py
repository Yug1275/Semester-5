import os
import re
from collections import defaultdict

# Step 1: Set the directory containing review text files
directory = r"C:\Users\PATEL YUG\Desktop\PDEU\Sem 5\Python\23BCP242\Lab1"  # Example: "reviews" folder in current directory

# Step 2: Initialize data structures
product_ratings = defaultdict(list)  # {product_id: [ratings]}
total_reviews = 0
valid_reviews = 0
invalid_reviews = 0

# Step 3: Regular expressions for extracting data
customer_id_pattern = r"Customer ID:\s*([A-Za-z0-9]{6})"
product_id_pattern = r"Product ID:\s*([A-Za-z0-9]{10})"
review_date_pattern = r"Review Date:\s*(\d{4}-\d{2}-\d{2})"
rating_pattern = r"Rating:\s*([1-5])"
review_text_pattern = r"Review Text:\s*(.+)"

# Step 4: Go through each file in the directory
for filename in os.listdir(directory):
    if filename.endswith(".txt"):
        filepath = os.path.join(directory, filename)
        try:
            with open(filepath, 'r') as file:
                content = file.read()

                # Step 5: Split reviews by double newlines
                reviews = content.strip().split("\n\n")

                for review in reviews:
                    total_reviews += 1

                    # Extract data using regex
                    customer_id = re.search(customer_id_pattern, review)
                    product_id = re.search(product_id_pattern, review)
                    review_date = re.search(review_date_pattern, review)
                    rating = re.search(rating_pattern, review)
                    review_text = re.search(review_text_pattern, review)

                    # Check if all parts are present
                    if all([customer_id, product_id, review_date, rating, review_text]):
                        product = product_id.group(1)
                        rate = int(rating.group(1))
                        product_ratings[product].append(rate)
                        valid_reviews += 1
                    else:
                        invalid_reviews += 1

        except Exception as e:
            print(f"Error reading {filename}: {e}")

# Step 6: Calculate average ratings
average_ratings = {
    product: sum(ratings) / len(ratings)
    for product, ratings in product_ratings.items()
}

# Step 7: Find top 3 products
top_3 = sorted(average_ratings.items(), key=lambda x: x[1], reverse=True)[:3]


print("Roll No : 23BCP242\nName : Yug Jagdishchandra Patel") 
# Step 8: Write summary to summary.txt
try:
    with open(r"C:\Users\PATEL YUG\Desktop\PDEU\Sem 5\Python\23BCP242\Lab1\summary.txt", "w") as summary_file:
        summary_file.write(f"Total Reviews Processed: {total_reviews}\n")
        summary_file.write(f"Valid Reviews: {valid_reviews}\n")
        summary_file.write(f"Invalid Reviews: {invalid_reviews}\n\n")
        summary_file.write("Top 3 Products:\n")
        for idx, (product, avg) in enumerate(top_3, start=1):
            summary_file.write(f"{idx}. Product ID: {product}, Average Rating: {avg:.2f}\n")
    print("✅ Summary written to 'summary.txt'")
except Exception as e:
    print(f"Error writing summary file: {e}")
