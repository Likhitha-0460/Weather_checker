import re

with open('weather_app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace list-style API_KEY with proper string
fixed = re.sub(r"API_KEY\s*=\s*\[.*?\]\s*", 'API_KEY = "c4e43ae651b1e7c8b19e14e9fff5dbba"\n', content)

with open('weather_app.py', 'w', encoding='utf-8') as f:
    f.write(fixed)

print("Done! API_KEY is now a proper string.")
