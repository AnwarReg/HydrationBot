import json
import urllib.request
import urllib.parse
import os
import random
import datetime
import time

# --- CONFIGURATION ---
# Note: SIMPLEPUSH_KEY is retrieved from environment variables in Lambda.
SIMPLEPUSH_URL = "https://api.simplepush.io/send"

# --- MESSAGES (The Cuteness Engine) ---
MESSAGES = [
    "if (thirst == True) { drink(water); } 💧",
    "Solving for dH/dt: Your hydration levels are dropping! Stabilize system now. 📉 -> 📈",
    "Optimization Alert: RAM (Random Access Moisture) levels critical. ⚠️",
    "404: Hydration Not Found. Please refresh your session. 🔄",
    "Warning: Low hydraulic pressure detected in user system. Refill required. 🚰",
    "Your brain is running on O(1) hydration. Let's get it to O(n) flow! 🧠💦",
    "Garbage Collection triggered: clear out toxins with a glass of water! 🗑️🌊",
    "Hydration is the new encryption: secure your health with 256-bit H2O. 🔒💧",
    "git commit -m 'Drank water' 🚀",
    "while(alive) { drink_water(); } ICPSR (Infinity Loop of refreshing) ♾️",
    "System Update: H2O patch available. Install now? [Yes] 📥",
    "Are you a TCP packet? Because I'm acknowledging your need for water. SYN-ACK 🌊",
    "Refactoring body composition... 60% water required. 💧",
    "Stack Overflow? No, Stack Underflow! Pour more water. 🥛",
    "Sudo drink water. 🐳"
]

def get_random_message():
    return random.choice(MESSAGES)

def get_eastern_time():
    """
    Returns the current time in US/Eastern (EST/EDT).
    AWS Lambda runs in UTC, so we subtract 5 hours (standard) or 4 (DST).
    For simplicity and robustness without external libs like pytz, we will use a fixed offset of -5 (EST).
    If strict daylight savings accuracy is needed, we can implement more complex logic, 
    but -5 is generally sufficient for 8am-7pm windows.
    """
    # UTC time
    utc_now = datetime.datetime.utcnow()
    
    # Simple EST offset (UTC-5)
    # Note: This doesn't account for DST (EDT is UTC-4). 
    # To be safe for the 8am-7pm window, we can assume UTC-5. 
    # 8am EST is 13:00 UTC. 8am EDT is 12:00 UTC.
    # 7pm EST is 00:00 UTC (next day). 7pm EDT is 23:00 UTC.
    
    est_offset = datetime.timedelta(hours=-5)
    eastern_time = utc_now + est_offset
    return eastern_time

def send_notification(key):
    message = get_random_message()
    
    # Construct payload
    payload = {
        "key": key,
        "title": "Hydration Protocol 💧",
        "msg": message,
        "actions": ["Done! 💧", "Busy! 🏃‍♀️"]
    }
    
    # Encode payload
    data = json.dumps(payload).encode('utf-8')
    
    # Create request
    req = urllib.request.Request(SIMPLEPUSH_URL, data=data, headers={'Content-Type': 'application/json'})
    
    try:
        with urllib.request.urlopen(req) as response:
            response_body = response.read().decode('utf-8')
            print(f"Notification sent! Response: {response_body}")
            return True
    except urllib.error.URLError as e:
        print(f"Error sending notification: {e}")
        return False

def lambda_handler(event, context):
    print("💧 Hydro-Hottie Lambda Triggered 💧")
    
    # 1. Get Environment Variable
    simplepush_key = os.environ.get('SIMPLEPUSH_KEY')
    if not simplepush_key:
        print("ERROR: SIMPLEPUSH_KEY environment variable not set.")
        return {
            'statusCode': 500,
            'body': json.dumps('Missing SIMPLEPUSH_KEY')
        }

    # 2. Check Time Window (US/Eastern)
    eastern_time = get_eastern_time()
    current_hour = eastern_time.hour
    print(f"Current Eastern Time: {eastern_time}")
    
    # Window: 8:00 AM to 8:00 PM EST (20:00)
    # Cron Schedule: cron(0 13-01/2 * * ? *)
    # 13 UTC = 8 AM EST
    # 01 UTC = 8 PM EST
    
    if 8 <= current_hour <= 20:
        print(f"Time is within active window (8 AM - 8 PM). Sending hydration check...")
        success = send_notification(simplepush_key)
        if success:
             return {
                'statusCode': 200,
                'body': json.dumps('Hydration reminder sent!')
            }
        else:
            return {
                'statusCode': 500,
                'body': json.dumps('Failed to send notification via Simplepush')
            }
    else:
        print("Outside active hours. No hydration needed.")
        return {
            'statusCode': 200,
            'body': json.dumps('Outside active hours. No action taken.')
        }

if __name__ == "__main__":
    # Local Test Run
    # Set a dummy key for testing or use a real one if you have it exported
    os.environ['SIMPLEPUSH_KEY'] = 'TEST_KEY' 
    lambda_handler(None, None)
