#!/usr/bin/env python
# coding: utf-8

# In[1]:


# alarm.py
import time
from datetime import datetime, date

def play_sound():
    try:
        import winsound
        winsound.Beep(1000, 1000)  # 1kHz for 1 second
    except Exception:
        print("\a")  # terminal bell as a fallback

def parse_time(hhmm: str) -> datetime:
    today = date.today()
    hour, minute = map(int, hhmm.split(":"))
    return datetime(today.year, today.month, today.day, hour, minute)

target_str = input("Alarm time (HH:MM 24h): ").strip()
try:
    target = parse_time(target_str)
    print(f"Waiting until {target.strftime('%H:%M')} ...")
    while datetime.now() < target:
        time.sleep(1)
    print("Alarm!")
    play_sound()
except Exception:
    print("Invalid time format.")


# In[ ]:




