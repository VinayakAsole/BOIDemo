# sample_data.py - Upgraded mock data seed and stream engine for Hackathon Winner Edition

import pandas as pd
import random
from datetime import datetime, timedelta

def generate_mock_bank_data(num_rows=25):
    """
    Generates a realistic mock dataframe containing both PII and non-PII banking columns.
    Used for demonstrating the bulk CSV scanner.
    """
    first_names = ["Arjun", "Aditya", "Neha", "Priya", "Rahul", "Vikram", "Sneha", "Karan", "Ananya", "Rajesh", "Deepika", "Sanjay", "Kiran", "Amit", "Pooja"]
    last_names = ["Sharma", "Verma", "Patel", "Mehta", "Singh", "Joshi", "Gupta", "Rao", "Nair", "Das", "Reddy", "Choudhury", "Iyer", "Sen", "Mishra"]
    domains = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "boi-net.co.in", "customer-bank.in"]
    
    data = []
    start_date = datetime(2026, 1, 1)
    
    for i in range(num_rows):
        fname = random.choice(first_names)
        lname = random.choice(last_names)
        name = f"{fname} {lname}"
        
        email = f"{fname.lower()}.{lname.lower()}{random.randint(10,99)}@{random.choice(domains)}"
        phone = f"+91 {random.randint(7000, 9999)} {random.randint(10000, 99999)}"
        
        cc_prefix = random.choice(["4532", "5422", "3782", "6011"])
        cc = f"{cc_prefix}-{random.randint(1000,9999)}-{random.randint(1000,9999)}-{random.randint(1000,9999)}"
        
        tx_id = f"BOI-TX-{random.randint(1000000, 9999999)}"
        tx_date = (start_date + timedelta(days=random.randint(0, 150))).strftime("%Y-%m-%d %H:%M:%S")
        amount = round(random.uniform(500.0, 125000.0), 2)
        balance = round(random.uniform(10000.0, 1500000.0), 2)
        
        ifsc = f"BKID000{random.randint(1000, 9999)}"
        acc_num = f"{random.randint(4000, 4999)} {random.randint(1000, 9999)} {random.randint(10000, 99999)}"
        
        data.append({
            "Transaction_ID": tx_id,
            "Transaction_Date": tx_date,
            "Customer_Name": name,
            "Account_Number": acc_num,
            "IFSC_Code": ifsc,
            "Credit_Card": cc,
            "Email_Address": email,
            "Phone_Number": phone,
            "Amount_INR": amount,
            "Balance_INR": balance,
            "Risk_Category": random.choice(["Low", "Low", "Medium", "High"])
        })
        
    return pd.DataFrame(data)

def generate_mock_api_payload():
    """
    Generates a realistic, highly nested banking API transaction request payload.
    Used for streaming network tap simulation.
    """
    first_names = ["Arjun", "Neha", "Rahul", "Priya", "Vikram", "Sneha", "Karan", "Ananya", "Amit", "Pooja"]
    last_names = ["Sharma", "Verma", "Patel", "Singh", "Joshi", "Gupta", "Rao", "Nair", "Reddy", "Iyer"]
    domains = ["gmail.com", "yahoo.com", "boi-customers.co.in", "corporate-net.in"]
    channels = ["MOBILE_BANKING_APP", "NET_BANKING_PORTAL", "UPI_GATEWAY_BOI", "ATM_ATMOSPHERE_API"]
    
    fname_s = random.choice(first_names)
    lname_s = random.choice(last_names)
    sender = f"{fname_s} {lname_s}"
    sender_email = f"{fname_s.lower()}.{lname_s.lower()}@{random.choice(domains)}"
    sender_phone = f"+91 {random.randint(7000, 9999)} {random.randint(50000, 99999)}"
    sender_card = f"{random.choice(['4532', '5422'])}-{random.randint(1000,9999)}-{random.randint(1000,9999)}-{random.randint(1000,9999)}"
    sender_acc = f"4098-{random.randint(1000,9999)}-{random.randint(10000,99999)}"
    
    fname_r = random.choice(first_names)
    lname_r = random.choice(last_names)
    recipient = f"{fname_r} {lname_r}"
    recipient_acc = f"6099-{random.randint(1000,9999)}-{random.randint(10000,99999)}"
    
    req_id = f"BOI-API-REQ-{random.randint(10000000, 99999999)}"
    timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.000Z")
    
    payload = {
        "api_header": {
            "request_id": req_id,
            "gateway_channel": random.choice(channels),
            "timestamp": timestamp,
            "security_encryption": "NONE" # highlights lack of PII security on incoming raw data
        },
        "transaction_routing": {
            "origin_ip": f"{random.randint(10,192)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}",
            "ifsc_code": f"BKID000{random.randint(1000,9999)}"
        },
        "sender_profile": {
            "name": sender,
            "auth_details": {
                "registered_email": sender_email,
                "registered_phone": sender_phone,
                "credit_card": sender_card,
                "account_number": sender_acc
            }
        },
        "recipient_profile": {
            "name": recipient,
            "account_number": recipient_acc
        },
        "financial_details": {
            "amount": round(random.uniform(500.0, 150000.0), 2),
            "currency": "INR",
            "remarks": f"Transfer to {recipient} for custom services"
        }
    }
    
    return payload
