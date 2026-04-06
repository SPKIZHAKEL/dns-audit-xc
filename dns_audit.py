import requests
import json
from openpyxl import Workbook
import csv

# -----------------------------
# CONFIGURATION
# -----------------------------
API_TOKEN = "<API_token_value>"
TENANT = "<tenant name>"   # e.g. "mycompany"
ZONE_NAME = "<zone name>"

# Base URL
BASE_URL = f"https://{TENANT}.console.ves.volterra.io/api/config/dns/namespaces/system/dns_zones/{ZONE_NAME}"

# Headers
headers = {
    "Authorization": f"APIToken {API_TOKEN}",
    "Content-Type": "application/json"
}

# -----------------------------
# FUNCTION TO FETCH DNS RECORDS
# -----------------------------
def get_dns_records():
    records = []
    url = BASE_URL

    while url:
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            print(response.text)
            return
        # print(response.json())
        data = response.json();
        # print(data['spec'])
        # print(data);

        # Extract records
        items = data.get("items", [])
        records.extend(items)

        # Pagination handling
        url = data.get("next_page", None)

    return data['spec']

def extract_values(name_obj):
    v = name_obj.get("values")
    if v:
        return ", ".join(v) if isinstance(v, list) else str(v)

    v = name_obj.get("value")
    if v:
        return str(v)

    return "N/A"

# -----------------------------
# MAIN

# -----------------------------
wb = Workbook()
ws = wb.active
ws.title = "DNS Records"


file_name = f"{ZONE_NAME}_dns_records.csv"

if __name__ == "__main__":
    dns_records = get_dns_records()
    print(dns_records)
    if not dns_records:
        print("No records found.")
    else:
        print(f"\nDNS Records in zone: {ZONE_NAME}\n")

    with open(file_name, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Values", "Type", "TTL"])
        for record in dns_records['primary']['default_rr_set_group']:
            
            record_type = list(record.keys())[1]
            name = record[record_type]
            ttl = record.get("ttl", "N/A")

            # Value depends on type
            # rdata = record.get("rdata", {})

            print(f"Name: {name}")
            print(f"Type: {record_type}")
            print(f"TTL: {ttl}")
            # print(f"Data: {json.dumps(rdata)}")
            print("-" * 40)

            

            
            

            # Header
            

            # Data rows
            name1 = name.get("name", "N/A")
            values = extract_values(name)
            record_type1 = record_type
            ttl = record.get("ttl", "N/A")

            writer.writerow([name1, values, record_type1, ttl])

print(f"CSV file created: {file_name}")

            # ###########
            # name1 = name.get("name", "N/A")
            # values = extract_values(name)
            # record_type1 = record_type
            # ttl = record.get("ttl", "N/A")

            # ws.append([name1, values, record_type1, ttl])
            
            # # ws.append(["Name", "Values", "Type", "TTL"])

# file_name = f"{ZONE_NAME}_dns_records.xlsx"
# wb.save(file_name)




# print(f"Excel file created: {file_name}")
