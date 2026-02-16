import json
import urllib.request
import urllib.parse
import datetime
import random

# --- CONFIGURATION ---
# Replace 'sunshine-water' with the exact name she subscribed to in ntfy
TOPIC_NAME = "sunshine-water"
NTFY_URL = f"https://ntfy.sh/{TOPIC_NAME}"

# --- MESSAGES (The Banter & Love Engine) ---
MESSAGES = [
    "Drink your water. Don't make me come over there and coach your hydration. 🥊",
    "You're dehydrated. Your brain is lagging. Fix it. Now. 💧",
    "Hydrate or diedrate. (Just kidding, but seriously, drink up). 💀🥤",
    "If you have time to check this notification, you have time to take a sip. Move! 🏃‍♀️",
    "Stop being stubborn and drink some water. It’s literally one job. 🙄💦",
    "Just a reminder that I love you... and your kidneys do too. ❤️",
    "Thinking of you! Take a water break for me? 🥰",
    "Stay hydrated, beautiful. I need you at 100% for later. ✨",
    "A quick sip for a quick smile. Miss you! 💋",
    "Water check, Mrs. Meyer! Do it for me. 🥰",
    "Hydration Protocol: Activated. Step 1: Drink. Step 2: Smile. 😊"
]

def get_eastern_time():
    # AWS Lambda runs in UTC. EST is UTC-5.
    utc_now = datetime.datetime.utcnow()
    est_offset = datetime.timedelta(hours=-5)
    return utc_now + est_offset

def send_notification():
    message = random.choice(MESSAGES)
    
    # We encode the body as utf-8. 
    # ntfy handles the emojis in the body perfectly.
    data = message.encode('utf-8')
    
    # We use ntfy 'Tags' for emojis in the title to avoid Header Encoding errors.
    # 'droplet' becomes 💧 and 'heart' becomes ❤️ automatically.
    req = urllib.request.Request(
        NTFY_URL, 
        data=data, 
        method='POST'
    )
    
    req.add_header("Title", "Hydration Protocol")
    req.add_header("Tags", "droplet,heart")
    req.add_header("Priority", "4")
    
    try:
        with urllib.request.urlopen(req) as response:
            print(f"✅ ntfy sent! Message: {message}")
            return True
    except Exception as e:
        print(f"❌ Error sending to ntfy: {e}")
        return False

def lambda_handler(event, context):
    print("💧 Liquid Love Lambda Triggered 💧")
    
    eastern_time = get_eastern_time()
    current_hour = eastern_time.hour
    print(f"Current Eastern Time: {eastern_time}")
    
    # --- TESTING MODE ---
    # Change back to 'if 8 <= current_hour <= 20:' after testing!
    if True: 
        success = send_notification()
        if success:
            return {'statusCode': 200, 'body': 'Notification sent!'}
        else:
            return {'statusCode': 500, 'body': 'Failed to send to ntfy'}
    else:
        print("🌙 Outside active hours. No action taken.")
        return {'statusCode': 200, 'body': 'Outside active hours.'}