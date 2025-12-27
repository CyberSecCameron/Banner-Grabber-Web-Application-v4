
# Author: Cameron Noakes.

# import necessary libraries.
import requests
import csv
import json
import os
from urllib.parse import urlparse
from datetime import datetime

def is_valid_url(url):
    """Check if the URL is well-formed."""
    try:
        # break down the URL
        result = urlparse(url)
        # Valid URL must have http/https and DQDN (e.g., example.com)
        return all([result.scheme, result.netloc])
    
    except ValueError:
        # If URL parsing fails, it's invalid...
        return False

def check_security_headers(headers):
    """Check for common security headers and their presence on specified URL/s"""

# Dictionary of common security headers and their names
    security_headers = {
        'Strict-Transport-Security': 'HSTS',         # Prevents SSL stripping attacks
        'Content-Security-Policy': 'CSP',            # Mitigates XSS attacks
        'X-Frame-Options': 'X-Frame-Options',        # Prevents clickjacking
        'X-XSS-Protection': 'X-XSS-Protection',      # Prevents reflected XSS attacks
        'X-Content-Type-Options': 'X-Content-Type-Options',  # Prevents MIME-type sniffing
        'Referrer-Policy': 'Referrer-Policy',        # Controls when the browser sends the referrer header
        'Feature-Policy': 'Feature-Policy',          # Controls the use of certain browser features
        'Permissions-Policy': 'Permissions-Policy'   # Newer version of Feature-Policy (used for privacy features)
    }

    # init a dict for result storage
    result = {}
    
    # Loop through the headers and check if each security header is present
    for header, header_name in security_headers.items():
        # If header exists in the response, store its value, otherwise mark as 'Not Present'
        if header in headers:
            result[header_name] = headers[header]
        else:
            result[header_name] = 'Not Present'
    
    # Return the dictionary of security headers found or missing
    return result

def grab_banner(url):
    """Grab HTTP headers (banner) and check security headers for a given URL."""
    
    # First, validate if the URL is well-formed
    if not is_valid_url(url):
        print(f"Invalid URL: {url}. Please provide a valid URL with scheme (e.g., https://).")
        return None

    try:
        # Send a GET request to the URL for retrieval.
        response = requests.get(url)

        # Check if the response is successful (HTTP status code 200)
        if response.status_code != 200:
            print(f"Error: Received HTTP {response.status_code} response for {url}.")
            return None

        # Prepare a dictionary with the relevant information for saving
        headers_info = {
            'url': url,  # Store the target URL
            'status_code': response.status_code,  
            'http_version': response.raw.version,  # (e.g., HTTP/1.1)
            'headers': dict(response.headers),  # Store response headers
            'security_headers': check_security_headers(response.headers),  # Check for security-related headers
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # Timestamp of when the request was made
        }

        return headers_info  # Return the collected data

    except requests.exceptions.RequestException as e:
        # If an error occurs during the request, display the error message
        print(f"Request failed for {url}: {e}")
        return None

def save_to_json(data, filename):
    """Save the collected data to a JSON file."""
    
    try:
        # Open the specified file in write mode and store the data in JSON format
        with open(filename, 'w') as json_file:
            json.dump(data, json_file, indent=4)  # Pretty-print JSON with an indentation level
        print(f"Saved results to {filename}")
        
    # error handling.
    except Exception as e:
        # If saving the file fails, display an error message
        print(f"Failed to save {filename}: {e}")



def process_single_url():
    """Prompt the user for a single URL, grab the banner, and save it to a JSON file."""
    
    
    # Prompt user to input a single URL
    url = input("Enter the URL to grab the banner for: ")
    
    
    # Call the grab_banner function to get the response data
    headers_info = grab_banner(url)
    
    
    # If the headers information is successfully retrieved
    if headers_info:
        # Generate a timestamp to ensure unique filenames
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        
        # Use the domain and timestamp for the filename
        filename = f"{urlparse(url).netloc}_{timestamp}.json"
        
        # Save the results to the generated filename
        save_to_json(headers_info, filename)



def process_csv_file(csv_filename):
    """Read URLs from a CSV file, process each URL, and save results to individual JSON files."""
    
    
    try:
        # Open the CSV file for reading
        with open(csv_filename, 'r') as file:
            
            
            # Use CSV reader to parse the file
            csv_reader = csv.reader(file)
            
            # Iterate through each row (which should contain a URL)
            for row in csv_reader:
                url = row[0].strip()  # Strip any extra spaces around the URL
                print(f"Processing {url}...")
                
                
                # Call the grab_banner function to get the response data
                headers_info = grab_banner(url)
                
                
                if headers_info:
                    # Generate a timestamp for the filename
                    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                    
                    # Use the domain and timestamp as the filename
                    filename = f"{urlparse(url).netloc}_{timestamp}.json"
                    
                    # Save the results to the generated filename
                    save_to_json(headers_info, filename)
                    
    # error handling for exceptions and file not found.              
    except FileNotFoundError:
        # If the CSV file is not found, display an error message
        print(f"CSV file {csv_filename} not found.")
        
        
    except Exception as e:
        # Handle any other exceptions that may occur during CSV processing
        print(f"Error processing CSV file: {e}")




# Main execution starts here
if __name__ == "__main__":
    # Prompt user to choose between processing a single URL or a CSV file
    choice = input("Choose an option: (1) Process a single URL (2) Process a CSV file: ")

    # Option 1: Process a single URL
    if choice == "1":
        process_single_url()
        
        
    # Option 2: Process a CSV file containing a list of URLs
    elif choice == "2":
        # Prompt user for the path to the CSV file
        csv_filename = input("Enter the path to the CSV file: ")
        # Call the function to process URLs from the CSV file
        process_csv_file(csv_filename)
        
        
    else:
        # If the input is not 1 or 2, show an error message
        print("Invalid choice. Please choose either 1 or 2.")
