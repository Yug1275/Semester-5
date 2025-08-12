import csv
import sys
import os

# File paths
TRAIN_FILE = r"c:\Users\PATEL YUG\Desktop\PDEU\Sem 5\Python\23BCP242\Lab3\trains.csv"
PASSENGER_FILE = r"c:\Users\PATEL YUG\Desktop\PDEU\Sem 5\Python\23BCP242\Lab3\passengers.csv"

# Global dictionaries
trains = {}
revenue = {}
  
def load_trains(file_path):
    """Load train data from CSV into a dictionary."""
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                train_id = row["Train ID"]
                trains[train_id] = {
                    "Train Name": row["Train Name"],
                    "Source Station": row["Source Station"],
                    "Destination Station": row["Destination Station"],
                    "Total Seats": int(row["Total Seats"]),
                    "Fare per Seat": int(row["Fare per Seat"])
                }
            
                revenue[train_id] = 0  # Initialize revenue
    except FileNotFoundError:
        sys.exit(f"[ERROR] Train data file '{file_path}' not found.")
    except Exception as e:
        sys.exit(f"[ERROR] Problem reading train data: {e}")


def load_passengers_and_book(file_path):
    """Load passengers from CSV and attempt bookings."""
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row["Passenger Name"].strip()
                train_id = row["Train ID"].strip()
                try:
                    tickets = int(row["Number of Tickets"])
                    book_ticket(name, train_id, tickets)
                except ValueError:
                    print(f"[ERROR] Invalid number of tickets for passenger '{name}'. Skipping booking.")
    except FileNotFoundError:
        sys.exit(f"[ERROR] Passenger data file '{file_path}' not found.")
    except Exception as e:
        sys.exit(f"[ERROR] Problem reading passenger data: {e}")


def book_ticket(name, train_id, num_tickets):
    """Book ticket if seats are available and update train data."""
    if train_id not in trains:
        print(f"[ERROR] Invalid Train ID '{train_id}' for passenger {name}.")
        return

    train = trains[train_id]
    available_seats = train["Total Seats"]
    fare = train["Fare per Seat"]

    if num_tickets <= available_seats:
        total_fare = fare * num_tickets
        trains[train_id]["Total Seats"] -= num_tickets
        revenue[train_id] += total_fare
        print(f"[SUCCESS] Booking confirmed for {name} on train {train_id} ({train['Train Name']}). Total fare: ₹{total_fare}")
    else:
        print(f"[FAILED] Not enough seats for {name} on train {train_id}. Requested: {num_tickets}, Available: {available_seats}")


def update_trains_csv(file_path):
    """Write updated train data back to the CSV file."""
    try:
        with open(file_path, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Train ID", "Train Name", "Source Station", "Destination Station", "Total Seats", "Fare per Seat"])
            for tid, details in trains.items():
                writer.writerow([tid, details["Train Name"], details["Source Station"], details["Destination Station"],
                                 details["Total Seats"], details["Fare per Seat"]])
        print("\n[INFO] trains.csv has been updated successfully.")
    except Exception as e:
        print(f"[ERROR] Could not update trains.csv: {e}")


def generate_report_1():
    """Report 1: Show train details and seat availability."""
    print("\n--- Report 1: Train Details and Seat Availability ---")
    print(f"{'Train ID':<8} {'Train Name':<20} {'Source':<15} {'Destination':<15} {'Seats Left':<10}")
    for tid, details in trains.items():
        print(f"{tid:<8} {details['Train Name']:<20} {details['Source Station']:<15} {details['Destination Station']:<15} {details['Total Seats']:<10}")


def generate_report_2():
    """Report 2: Show train-wise total revenue."""
    print("\n--- Report 2: Train-wise Total Revenue ---")
    print(f"{'Train ID':<8} {'Train Name':<20} {'Revenue (₹)':<15}")

    total_revenue=0

    for tid, amount in revenue.items():
        print(f"{tid:<8} {trains[tid]['Train Name']:<20} ₹{amount:<15}")
        total_revenue+=amount

    print(f"The total revenue of all the trains is {total_revenue}")

def main():
    load_trains(TRAIN_FILE)
    load_passengers_and_book(PASSENGER_FILE)
    update_trains_csv(TRAIN_FILE)  
    generate_report_1()
    generate_report_2()


if __name__ == "__main__":
    main()
