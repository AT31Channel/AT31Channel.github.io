#!/usr/bin/env python3
"""
Generate realistic sample data for AWS Glue Data Catalog Workshop
This script creates CSV files with realistic data for testing ML classification and tagging
"""

import csv
import json
import random
from datetime import datetime, timedelta
from faker import Faker
import pandas as pd
import os

# Initialize Faker for generating realistic data
fake = Faker()

def generate_customer_data(num_records=100):
    """Generate realistic customer data with PII"""
    customers = []
    customer_types = ['Premium', 'Standard', 'Basic']

    for i in range(1, num_records + 1):
        customer = {
            'customer_id': i,
            'first_name': fake.first_name(),
            'last_name': fake.last_name(),
            'email': fake.email(),
            'phone': fake.phone_number(),
            'ssn': fake.ssn(),
            'address': fake.street_address(),
            'city': fake.city(),
            'state': fake.state_abbr(),
            'zip_code': fake.zipcode(),
            'country': 'USA',
            'registration_date': fake.date_between(start_date='-2y', end_date='today'),
            'customer_type': random.choice(customer_types),
            'credit_score': random.randint(300, 850),
            'annual_income': random.randint(25000, 150000)
        }
        customers.append(customer)

    return customers

def generate_transaction_data(num_records=500):
    """Generate realistic transaction data"""
    transactions = []
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Apple Pay', 'Google Pay']
    statuses = ['Completed', 'Failed', 'Pending']
    categories = ['Electronics', 'Books', 'Clothing', 'Home & Garden', 'Sports', 'Beauty']

    for i in range(1, num_records + 1):
        transaction = {
            'transaction_id': f'T{i:04d}',
            'customer_id': random.randint(1, 100),
            'product_id': f'P{random.randint(101, 200)}',
            'transaction_date': fake.date_time_between(start_date='-1y', end_date='now'),
            'amount': round(random.uniform(10.00, 999.99), 2),
            'payment_method': random.choice(payment_methods),
            'status': random.choice(statuses),
            'discount_applied': round(random.uniform(0.00, 0.25), 2),
            'merchant_category': random.choice(categories),
            'location': fake.city(),
            'ip_address': fake.ipv4()
        }
        transactions.append(transaction)

    return transactions

def generate_inventory_data(num_records=100):
    """Generate realistic inventory data"""
    inventory = []
    categories = ['Electronics', 'Books', 'Clothing', 'Home & Garden', 'Sports', 'Beauty']
    brands = ['BrandA', 'BrandB', 'BrandC', 'BrandD', 'BrandE']

    for i in range(101, 101 + num_records):
        product = {
            'product_id': f'P{i}',
            'product_name': fake.catch_phrase(),
            'category': random.choice(categories),
            'subcategory': fake.word(),
            'brand': random.choice(brands),
            'price': round(random.uniform(10.00, 999.99), 2),
            'cost': 0,  # Will calculate based on price
            'margin': round(random.uniform(0.20, 0.70), 2),
            'supplier': f'Supplier {chr(65 + random.randint(0, 25))}',
            'description': fake.text(max_nb_chars=100),
            'weight_kg': round(random.uniform(0.1, 5.0), 1),
            'dimensions_cm': f'{random.randint(10,50)}x{random.randint(10,50)}x{random.randint(1,20)}',
            'stock_quantity': random.randint(0, 1000),
            'warehouse_location': f'Warehouse {chr(65 + random.randint(0, 7))}',
            'last_updated': fake.date_time_between(start_date='-30d', end_date='now')
        }
        # Calculate cost based on price and margin
        product['cost'] = round(product['price'] * (1 - product['margin']), 2)
        inventory.append(product)

    return inventory

def generate_log_data(num_records=1000):
    """Generate realistic system log data"""
    logs = []
    log_levels = ['INFO', 'WARNING', 'ERROR', 'DEBUG']
    services = ['web-server', 'database', 'auth-service', 'payment-gateway', 'api-gateway']
    user_agents = ['Mozilla/5.0', 'Chrome/91.0', 'Safari/14.1', 'Edge/91.0']

    for i in range(num_records):
        log = {
            'timestamp': fake.date_time_between(start_date='-7d', end_date='now'),
            'log_level': random.choice(log_levels),
            'service': random.choice(services),
            'message': fake.sentence(),
            'user_id': random.randint(1, 100),
            'session_id': f'sess_{fake.lexify(text="??????")}',
            'ip_address': fake.ipv4(),
            'user_agent': random.choice(user_agents),
            'response_time_ms': random.randint(50, 5000),
            'status_code': random.choice([200, 201, 400, 401, 404, 500])
        }
        logs.append(log)

    return logs

def save_to_csv(data, filename):
    """Save data to CSV file"""
    if not data:
        print(f"No data to save for {filename}")
        return

    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = data[0].keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"✅ Generated {filename} with {len(data)} records")

def main():
    """Main function to generate all datasets"""
    print("🚀 Generating workshop datasets...")

    # Create raw directory
    os.makedirs('raw', exist_ok=True)

    # Generate datasets
    customers = generate_customer_data(100)
    transactions = generate_transaction_data(500)
    inventory = generate_inventory_data(100)
    logs = generate_log_data(1000)

    # Save to CSV files in raw/ directory
    save_to_csv(customers, 'raw/customer_info.csv')
    save_to_csv(transactions, 'raw/transactions.csv')
    save_to_csv(inventory, 'raw/inventory.csv')
    save_to_csv(logs, 'raw/logs.csv')

    # Generate schema metadata for ML training
    schema_metadata = [
        {'table_name': 'customer_info', 'column_name': 'first_name', 'data_type': 'string', 'category': 'PII'},
        {'table_name': 'customer_info', 'column_name': 'last_name', 'data_type': 'string', 'category': 'PII'},
        {'table_name': 'customer_info', 'column_name': 'email', 'data_type': 'string', 'category': 'PII'},
        {'table_name': 'customer_info', 'column_name': 'phone', 'data_type': 'string', 'category': 'PII'},
        {'table_name': 'customer_info', 'column_name': 'ssn', 'data_type': 'string', 'category': 'PII'},
        {'table_name': 'transactions', 'column_name': 'amount', 'data_type': 'float', 'category': 'Financial'},
        {'table_name': 'transactions', 'column_name': 'payment_method', 'data_type': 'string', 'category': 'Financial'},
        {'table_name': 'logs', 'column_name': 'message', 'data_type': 'string', 'category': 'Log'},
        {'table_name': 'logs', 'column_name': 'log_level', 'data_type': 'string', 'category': 'Log'},
        {'table_name': 'inventory', 'column_name': 'product_name', 'data_type': 'string', 'category': 'Business'},
        {'table_name': 'inventory', 'column_name': 'price', 'data_type': 'float', 'category': 'Business'}
    ]
    save_to_csv(schema_metadata, 'raw/schema_metadata.csv')

    # Generate lineage log (JSON)
    lineage_log = {
        "datasets": [
            {"name": "customer_info.csv", "source": "CRM System", "target": "Data Lake - Trusted Zone"},
            {"name": "transactions.csv", "source": "Payment Gateway", "target": "Data Lake - Trusted Zone"},
            {"name": "inventory.csv", "source": "ERP System", "target": "Data Lake - Trusted Zone"},
            {"name": "logs.csv", "source": "Application Logs", "target": "Data Lake - Raw Zone"}
        ],
        "generated_at": datetime.now().isoformat(),
        "version": "1.0"
    }

    with open('raw/lineage_log.json', 'w') as f:
        json.dump(lineage_log, f, indent=2)
    print("✅ Generated raw/lineage_log.json")

    # Generate tracks list (JSON) for music demo
    tracks_list = [
        {
            "track_id": 1,
            "title": "Digital Dreams",
            "artist": "Tech Harmony",
            "album": "Future Sounds",
            "duration_sec": 180,
            "genre": "Electronic",
            "release_year": 2024
        },
        {
            "track_id": 2,
            "title": "Data Symphony",
            "artist": "Algorithm Band",
            "album": "Binary Beats",
            "duration_sec": 210,
            "genre": "Synthwave",
            "release_year": 2024
        },
        {
            "track_id": 3,
            "title": "Cloud Nine",
            "artist": "AWS Collective",
            "album": "Infrastructure Anthems",
            "duration_sec": 195,
            "genre": "Ambient",
            "release_year": 2024
        }
    ]

    with open('raw/tracks_list.json', 'w') as f:
        json.dump(tracks_list, f, indent=2)
    print("✅ Generated raw/tracks_list.json")

    print("\n🎉 All datasets generated successfully!")
    print("📁 Files created in 'raw/' directory:")
    print("   - customer_info.csv (PII data)")
    print("   - transactions.csv (Financial data)")
    print("   - inventory.csv (Business data)")
    print("   - logs.csv (Operational data)")
    print("   - schema_metadata.csv (ML training data)")
    print("   - lineage_log.json (Data lineage)")
    print("   - tracks_list.json (Music demo data)")
    print("\n📤 Ready to upload to S3!")

if __name__ == "__main__":
    main()