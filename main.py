import csv
import matplotlib.pyplot as plt
from typing import List, Tuple, Dict
# Importing necessary libraries for data visualization
# matplotlib for plotting graphs
def parse_csv(filename: str) -> List[Tuple]:
    try: # Try to open and read the CSV file
        with open(filename, 'r', newline='', encoding='utf-8') as file: # Open the file in read mode
            reader = csv.reader(file)
            next(reader)
            for record in reader: # Iterate over each record in the CSV file
                if len(record) > 8:
                    try: # Try to convert the price to a float
                        price = float(record[8])
                        yield tuple(record[:8] + [price]) # Yield the record with the price as a float
                    except ValueError:
                        print(f"Invalid price value in record: {record}")
                else: # If the record has less than 9 columns, print a warning
                    print(f"Warning: Insufficient columns in record: {record}")
    except FileNotFoundError: # If the file is not found, print an error message
        print(f"Error: File '{filename}' not found.")
    except Exception as e: # If any other error occurs, print the error message
        print(f"An unexpected error occurred: {e}")
# Function to calculate the median of a list of numbers
def get_median(data: List[float]) -> float:
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2 # Calculate the middle index
    return (sorted_data[mid - 1] + sorted_data[mid]) / 2 if n % 2 == 0 else sorted_data[mid]
# Function to calculate various statistics from the data records
def calculate_statistics(records: List[Tuple]) -> Dict:
    prices = [] # List to store all the prices
    city_prices = {} # Dictionary to store the sum of prices for each city
    zip_prices = {} # Dictionary to store the sum of prices for each zip code
    property_type_prices = {} # Dictionary to store the sum of prices for each property type
    # Iterate over each record in the records list
    for record in records:
        if len(record) >= 9:
            city, zip_code, price = record[1], record[2], record[8]
            property_type = record[7] # Extract the property type from the record
            prices.append(price)
            # Update the price sums for each category
            city_prices[city] = city_prices.get(city, 0) + price
            zip_prices[zip_code] = zip_prices.get(zip_code, 0) + price # Update the price sums for each zip code
            property_type_prices[property_type] = property_type_prices.get(property_type, 0) + price
# Check if there are any prices to analyze
    if not prices:
        return "No valid price data to analyze in Data Sheet"
# Calculate and return the statistics
    return {
        'prices': { # Return the price statistics
            'min': min(prices),
            'max': max(prices),
            'total': sum(prices),
            'average': sum(prices) / len(prices),
            'median': get_median(prices)
        },
        'summaries': { # Return the summaries for each category
            'city': city_prices,
            'property_type': property_type_prices,
            'zip': zip_prices
        }
    }
# Function to print the calculated statistics
def print_statistics(stats: Dict) -> None:
    if not stats:
        print("No data to analyze.")
        return
# Print the price statistics
    price_stats = stats['prices']
    print(f"Price Statistics:")
    print(f"Minimum: ${price_stats['min']:,.2f}")
    print(f"Maximum: ${price_stats['max']:,.2f}")
    print(f"Sum: ${price_stats['total']:,.2f}")
    print(f"Avg: ${price_stats['average']:,.2f}")
    print(f"Median: ${price_stats['median']:,.2f}")
# Print the summaries by city
    print("\nSummaries by Property Type:")
    for prop_type, value in stats['summaries']['property_type'].items():
        print(f"{prop_type}: ${value:,.2f}")
# Print the summaries by other categories
    for category, data in stats['summaries'].items():
        if category != 'property_type': # Skip property type as it's already printed
            print(f"\nSummaries by {category.title()}:")
            for key, value in data.items(): # Print the summaries for each category
                print(f"{key}: ${value:,.2f}")
# Main function to execute the program
def main():
    filename = "RealEstateData.csv"
    records = list(parse_csv(filename))
    if records:
        stats = calculate_statistics(records)
        print_statistics(stats)
#End of the main function
if __name__ == "__main__":
    main()