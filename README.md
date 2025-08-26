# Gym Auto Booker 🏋️‍♂️

This project is a Python automation script using **Selenium** to automatically log in to a gym booking website, 
find available classes, book them, join waitlists, and verify bookings.  

It is designed to handle login retries, exceptions, and provide a summary of actions taken.

---

## 🚀 Features
- Automatic login with retry logic
- Books classes on **Tuesdays and Thursdays at 6:00 PM**
- Handles booking, waitlist, and already booked states
- Verification of confirmed bookings
- Provides a detailed booking summary

---

## 🛠️ Requirements
- Python 3.8+
- Google Chrome
- ChromeDriver (compatible with your Chrome version)
- Dependencies (install via pip):

```bash
pip install selenium
```

---

## ⚡ How It Works
1. Opens Chrome with a custom profile
2. Logs into the gym portal using your credentials
3. Searches for class cards and checks:
   - If the class is already booked
   - If you are already on the waitlist
   - If booking is possible
   - If waitlist is available
4. Clicks the appropriate button
5. Goes to "My Bookings" page and verifies results
6. Prints a **summary and verification report**

---

## 📂 Project Structure
```
.
├── main.py      # Main script
├── README.md    # Documentation
└── chrome_profile/  # Chrome user data (created automatically)
```

---

## ▶️ Usage
1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/gym-auto-booker.git
cd gym-auto-booker
```

2. Edit the script with your credentials:
```python
ACCOUNT_EMAIL = "your_email@example.com"
ACCOUNT_PASSWORD = "your_password"
```

3. Run the script:
```bash
python main.py
```

---

## ✅ Example Output
```
✓ Already booked: Spin on Tue 6:00 PM
✓ Successfully booked: Yoga on Thu 6:00 PM
✓ Joined waitlist for: Pilates on Thu 6:00 PM

--- BOOKING SUMMARY ---
Classes booked: 1
Waitlists joined: 1
Already booked/waitlisted: 1
Total Tuesday 6pm classes processed: 3

----VERIFICATION RESULT ----
✓ Verified: Spin on Tue
✓ Verified: Yoga on Thu
✓ Verified: Pilates on Thu
```

---

## 📜 License
MIT License - feel free to use and modify.
