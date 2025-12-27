# URL Banner Grabber and Security Header Checker

A Python script for retrieving HTTP headers (banners) from a URL, checking for the presence of security headers (such as HSTS, CSP, and others), and saving the output to JSON files. It also supports processing a list of URLs from a CSV file, saving the results for each URL in a separate JSON file.

## Features

- **URL Validation**: Ensures the provided URLs are well-formed before making HTTP requests.
- **HTTP Header Grabbing**: Retrieves all HTTP response headers from the target URL.
- **Security Header Detection**: Checks for common security headers like `Strict-Transport-Security` (HSTS), `Content-Security-Policy` (CSP), `X-Frame-Options`, and more.
- **Error Handling**: Gracefully handles errors, including invalid URLs and failed HTTP requests.
- **Timestamped JSON Output**: Saves the output to a JSON file, using the domain name and timestamp as the filename to ensure uniqueness.
- **CSV Processing**: Processes multiple URLs from a CSV file, saving results to individual JSON files for each URL.

## Requirements

- Python 3.x
- `requests` library (for sending HTTP requests)
- `csv` and `json` libraries (built-in)

### Install Required Libraries

To install the required libraries, run the following command:

```bash
pip install requests
```

Usage
1. Single URL Processing
The script can process a single URL and save the results to a JSON file.

Run the script:

```bash
python banner_grabber.py
```
Choose Option 1 to process a single URL.

Enter the target URL when prompted.

The HTTP headers and security headers will be saved in a JSON file with the format domain_name_timestamp.json.

Example:

```Enter the URL to grab the banner for: https://example.com
Saved results to example.com_20251227_123456.json
```
2. CSV File Processing
If you have a list of URLs in a CSV file (one URL per line), the script can process each URL and save the results to individual JSON files.

Prepare a CSV file (urls.csv) containing URLs, one per line.

Run the script:

```bash
python banner_grabber.py
```
Choose Option 2 to process a CSV file.

Enter the path to the CSV file when prompted.

The results for each URL will be saved to a separate JSON file.

Example:

```
Processing https://example.com...
Saved results to example.com_20251227_123456.json
Processing https://another-example.com...
Saved results to another-example.com_20251227_123457.json
```
3. Error Handling
If the script encounters an invalid URL, it will print an error message and skip processing for that URL.

If the server returns an error (non-200 status code), the script will notify you of the issue.

Functions
`is_valid_url(url)`
Checks if the provided URL is well-formed (contains both scheme and network location).

`check_security_headers(headers)`
Checks the HTTP response headers for common security headers such as:

Strict-Transport-Security (HSTS)

Content-Security-Policy (CSP)

X-Frame-Options

X-XSS-Protection

X-Content-Type-Options

Referrer-Policy

Feature-Policy

Permissions-Policy

Returns a dictionary indicating which security headers are present or missing.

`grab_banner(url)`
Sends an HTTP GET request to the provided URL and retrieves the HTTP headers. It also checks for the presence of security headers and returns the relevant information in a dictionary.

`save_to_json(data, filename)`
Saves the collected data to a JSON file with the provided filename.

`process_single_url()`
Prompts the user for a single URL, grabs the banner (headers), and saves the results to a timestamped JSON file.

`process_csv_file(csv_filename)`
Processes a CSV file containing URLs and saves the results for each URL in a separate JSON file.

File Structure
```bash
.
├── banner_grabber.py  # The main Python script
├── requirements.txt   # List of required dependencies (if needed)
├── urls.csv           # Sample CSV file with a list of URLs (for CSV processing)
└── README.md          # This README file
```

Example Output (JSON)
The results will be saved in a JSON file with the following structure:

```json
{
    "url": "https://example.com",
    "status_code": 200,
    "http_version": "11",
    "headers": {
        "Server": "nginx/1.21.6",
        "Date": "Thu, 27 Dec 2025 12:34:56 GMT",
        "Content-Type": "text/html; charset=UTF-8",
        "Connection": "keep-alive"
    },
    "security_headers": {
        "HSTS": "max-age=31536000; includeSubDomains",
        "CSP": "default-src 'self'",
        "X-Frame-Options": "DENY",
        "X-XSS-Protection": "1; mode=block",
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "no-referrer-when-downgrade",
        "Feature-Policy": "microphone 'none'",
        "Permissions-Policy": "geolocation=()"
    },
    "timestamp": "2025-12-27 12:34:56"
}
```