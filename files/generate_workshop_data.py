#!/usr/bin/env python3
"""
AWS Glue Data Catalog Workshop - Data Generation Script
This script generates sample data for the ML classification workshop.
"""

import argparse
import boto3
import pandas as pd
import numpy as np
from faker import Faker
import json
import os
from datetime import datetime, timedelta
import random

# Initialize Faker
fake = Faker()

def generate_customer_data(num_records=1000):
    """Generate customer demographic data"""
    print("Generating customer data...")
    
    customers = []
    for i in range(num_records):
        customer = {
            'customer_id': f'CUST_{i+1:06d}',
            'first_name': fake.first_name(),
            'last_name': fake.last_name(),
            'email': fake.email(),
            'phone': fake.phone_number(),
            'address': fake.address().replace('\n', ', '),
            'city': fake.city(),
            'state': fake.state(),
            'zip_code': fake.zipcode(),
            'date_of_birth': fake.date_of_birth(minimum_age=18, maximum_age=80),
            'registration_date': fake.date_between(start_date='-2y', end_date='today'),
            'customer_segment': random.choice(['Premium', 'Standard', 'Basic']),
            'annual_income': random.randint(25000, 150000)
        }
        customers.append(customer)
    
    return pd.DataFrame(customers)

def generate_transaction_data(num_records=5000):
    """Generate transaction records"""
    print("Generating transaction data...")
    
    transactions = []
    for i in range(num_records):
        transaction = {
            'transaction_id': f'TXN_{i+1:08d}',
            'customer_id': f'CUST_{random.randint(1, 1000):06d}',
            'product_id': f'PROD_{random.randint(1, 500):04d}',
            'transaction_date': fake.date_time_between(start_date='-1y', end_date='now'),
            'amount': round(random.uniform(10.0, 1000.0), 2),
            'quantity': random.randint(1, 10),
            'payment_method': random.choice(['Credit Card', 'Debit Card', 'Cash', 'PayPal']),
            'transaction_status': random.choice(['Completed', 'Pending', 'Cancelled']),
            'merchant_id': f'MERCH_{random.randint(1, 100):03d}',
            'category': random.choice(['Electronics', 'Clothing', 'Food', 'Books', 'Home'])
        }
        transactions.append(transaction)
    
    return pd.DataFrame(transactions)

def generate_inventory_data(num_records=500):
    """Generate inventory data"""
    print("Generating inventory data...")
    
    inventory = []
    for i in range(num_records):
        item = {
            'product_id': f'PROD_{i+1:04d}',
            'product_name': fake.catch_phrase(),
            'category': random.choice(['Electronics', 'Clothing', 'Food', 'Books', 'Home']),
            'brand': fake.company(),
            'price': round(random.uniform(5.0, 500.0), 2),
            'cost': round(random.uniform(2.0, 250.0), 2),
            'stock_quantity': random.randint(0, 1000),
            'reorder_level': random.randint(10, 100),
            'supplier_id': f'SUPP_{random.randint(1, 50):03d}',
            'weight': round(random.uniform(0.1, 10.0), 2),
            'dimensions': f"{random.randint(5, 50)}x{random.randint(5, 50)}x{random.randint(5, 50)}",
            'last_updated': fake.date_time_between(start_date='-30d', end_date='now')
        }
        inventory.append(item)
    
    return pd.DataFrame(inventory)

def generate_log_data(num_records=2000):
    """Generate application log data"""
    print("Generating log data...")
    
    logs = []
    log_levels = ['INFO', 'WARNING', 'ERROR', 'DEBUG']
    
    for i in range(num_records):
        log_entry = {
            'log_id': f'LOG_{i+1:08d}',
            'timestamp': fake.date_time_between(start_date='-7d', end_date='now'),
            'log_level': random.choice(log_levels),
            'source': random.choice(['web-server', 'api-gateway', 'database', 'auth-service']),
            'message': fake.sentence(),
            'user_id': f'USER_{random.randint(1, 1000):06d}' if random.random() > 0.3 else None,
            'ip_address': fake.ipv4(),
            'session_id': fake.uuid4(),
            'response_time': random.randint(50, 5000),
            'status_code': random.choice([200, 201, 400, 401, 403, 404, 500])
        }
        logs.append(log_entry)
    
    return pd.DataFrame(logs)

def upload_to_s3(dataframe, bucket_name, key, region):
    """Upload DataFrame to S3 as CSV"""
    try:
        # Create S3 client
        s3_client = boto3.client('s3', region_name=region)
        
        # Convert DataFrame to CSV
        csv_buffer = dataframe.to_csv(index=False)
        
        # Upload to S3
        s3_client.put_object(
            Bucket=bucket_name,
            Key=key,
            Body=csv_buffer,
            ContentType='text/csv'
        )
        
        print(f"✅ Successfully uploaded {key} to s3://{bucket_name}/{key}")
        
    except Exception as e:
        print(f"❌ Error uploading {key}: {str(e)}")

def create_schema_metadata():
    """Create schema metadata for ML classification"""
    schema_metadata = [
        {'column_name': 'customer_email', 'data_type': 'string', 'category': 'PII'},
        {'column_name': 'customer_phone', 'data_type': 'string', 'category': 'PII'},
        {'column_name': 'transaction_amount', 'data_type': 'double', 'category': 'Financial'},
        {'column_name': 'product_price', 'data_type': 'double', 'category': 'Financial'},
        {'column_name': 'log_level', 'data_type': 'string', 'category': 'Log'},
        {'column_name': 'product_name', 'data_type': 'string', 'category': 'Product'},
        {'column_name': 'transaction_date', 'data_type': 'timestamp', 'category': 'Financial'}
    ]
    
    return pd.DataFrame(schema_metadata)

def main():
    parser = argparse.ArgumentParser(description='Generate workshop data for AWS Glue Data Catalog')
    parser.add_argument('--bucket', required=True, help='S3 bucket name')
    parser.add_argument('--region', required=True, help='AWS region')
    parser.add_argument('--local-only', action='store_true', help='Generate files locally only')
    
    args = parser.parse_args()
    
    print("🚀 Starting data generation for AWS Glue Data Catalog Workshop...")
    
    # Create local directory
    os.makedirs('raw', exist_ok=True)
    
    # Generate datasets
    customer_df = generate_customer_data(1000)
    transaction_df = generate_transaction_data(5000)
    inventory_df = generate_inventory_data(500)
    log_df = generate_log_data(2000)
    schema_df = create_schema_metadata()
    
    # Save locally
    customer_df.to_csv('raw/customer_info.csv', index=False)
    transaction_df.to_csv('raw/transactions.csv', index=False)
    inventory_df.to_csv('raw/inventory.csv', index=False)
    log_df.to_csv('raw/logs.csv', index=False)
    schema_df.to_csv('raw/schema_metadata.csv', index=False)
    
    print("📁 Files saved locally in 'raw/' directory")
    
    if not args.local_only:
        # Upload to S3
        print(f"☁️ Uploading files to S3 bucket: {args.bucket}")
        
        upload_to_s3(customer_df, args.bucket, 'raw/customer_info.csv', args.region)
        upload_to_s3(transaction_df, args.bucket, 'raw/transactions.csv', args.region)
        upload_to_s3(inventory_df, args.bucket, 'raw/inventory.csv', args.region)
        upload_to_s3(log_df, args.bucket, 'raw/logs.csv', args.region)
        upload_to_s3(schema_df, args.bucket, 'raw/schema_metadata.csv', args.region)
    
    print("✅ Data generation completed successfully!")
    print("\n📊 Generated datasets:")
    print(f"   - Customer data: {len(customer_df)} records")
    print(f"   - Transaction data: {len(transaction_df)} records")
    print(f"   - Inventory data: {len(inventory_df)} records")
    print(f"   - Log data: {len(log_df)} records")
    print(f"   - Schema metadata: {len(schema_df)} records")

if __name__ == "__main__":
    main()
