Tiki Product Scraper
This project is a simple Python script to scrape product data from Tiki.vn, a leading e-commerce platform in Vietnam.

🚀 Key Features
Crawling Product Data: Automatically collect product details such as name, price, description, and quantity sold.

Using CSV files: Get a list of product IDs from a CSV file (product_id_ncds.csv).

Storing Data: Store the collected data to a CSV file (crawled_data_ncds.csv) for further analysis.

Error Handling: Includes an error handling mechanism to handle failed requests or invalid response data.

Rate Limiting: Randomly pause between API requests to avoid blocking.

📦 Requirements
Python 3: Make sure you have Python 3 installed.

Python Libraries: The following libraries are required:

pandas: To read and write data as a DataFrame.

requests: To send HTTP requests to Tiki's API.

tqdm: To display a progress bar when collecting data.

You can install them using pip:

Bash

pip install pandas requests tqdm

📋 How to use

Run the script with the following command:

Bash

python your_script_name.py
(Replace your_script_name.py with your file name, e.g. tiki_scraper.py)

⚙️ Configuration
You can customize the following variables in the script:

cookies and headers: These variables contain information needed to send requests to Tiki's API. If you encounter errors, you may need to update these cookies and headers by getting them from your web browser.

params: API request parameters, which can be adjusted to collect specific types of data.

time.sleep(): Adjusts a random sleep time range to change the rate at which data is collected.

df_id = pd.read_csv(...): Updates the path to the CSV file containing the product ID if you store it elsewhere.

⚠️ Important Note
This script works by calling Tiki's public API. Collecting data at a high frequency may violate Tiki's terms of service and may result in your IP address being blocked.

The cookies and headers in this script may expire. If the script stops working, you will need to update them by checking the network requests in your browser.

The purpose of this project is for educational and research purposes only. Please use responsibly.
