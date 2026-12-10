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
