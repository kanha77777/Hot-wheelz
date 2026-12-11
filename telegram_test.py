import os
import json
import urllib.request

token = os.environ["TELEGRAM_BOT_TOKEN"]
base = f"https://api.telegram.org/bot{token}"

def api(method, data=None):
    req = urllib.request.Request(
        f"{base}/{method}",
        data=json.dumps(data).encode() if data else None,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read())

updates = api("getUpdates")
messages = updates.get("result", [])

if not messages:
    print("Please send /start to your Telegram bot first.")
    raise SystemExit(1)

chat_id = messages[-1]["message"]["chat"]["id"]

result = api("sendMessage", {
    "chat_id": chat_id,
    "text": "✅ Hot Wheels Bot connected! Telegram test successful."
})

print("Telegram message sent successfully!")

# Hot Wheels product list for Mathura PIN 281001
products = [
    ("Toyota Supra", "1454828"),
    ("Click Shift", "804824"),
    ("Vintage Porsche 356", "796691"),
    ("'66 Porsche 906 Carrera 6", "773354"),
    ("Vintage Custom '70 Honda N600", "796563"),
    ("Mario Kart Mario Standard Kart", "771834"),
    ("Moto Fat Ride", "720748"),
    ("Custom GMC Panel Van", "773012"),
]

product_message = "🏎️ HOT WHEELS TRACKER\n"
product_message += "📍 PIN: 281001 (Mathura)\n\n"

for name, product_id in products:
    link = f"https://blinkit.com/prn/x/prid/{product_id}"
    product_message += (
        f"🚗 {name}\n"
        f"📦 Availability: NOT VERIFIED\n"
        f"🔗 {link}\n\n"
    )

api("sendMessage", {
    "chat_id": chat_id,
    "text": product_message
})

print("Hot Wheels product links sent!")
