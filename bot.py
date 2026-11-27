import os
import json
import random
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
SESSION = os.environ["SESSION"]
CHAT_ID = os.environ["CHAT_ID"]

with open("compliments.txt", "r", encoding="utf-8") as f:
    compliments = [line.strip() for line in f if line.strip()]

if not compliments:
    raise ValueError("Список комплиментов пока пуст")

state_file = "state.json"

if os.path.exists(state_file):
    with open(state_file, "r", encoding="utf-8") as f:
        state = json.load(f)
else:
    state = {"remaining": []}

remaining = state.get("remaining", [])

if not remaining or any(i >= len(compliments) for i in remaining):
    remaining = list(range(len(compliments)))
    random.shuffle(remaining)

index = remaining.pop()
message = compliments[index]

with TelegramClient(StringSession(SESSION), API_ID, API_HASH) as client:
    client.send_message(CHAT_ID, message)

with open(state_file, "w", encoding="utf-8") as f:
    json.dump({"remaining": remaining}, f)
