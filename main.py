import time

from selenium import webdriver
from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import os

# Create Chrome Profile and create account manually. Put YOUR email and password here:
ACCOUNT_EMAIL = "student@test.com"
ACCOUNT_PASSWORD = "password123"
GYM_URL = "https://appbrewery.github.io/gym/"

def retry(func,retries=7,description=None):
    for i in range(retries):
        print(f"Trying {description}. Attempt: {i+1}")
        try:
            return func()
        except TimeoutException:
            if i==retries-1:
                raise
            time.sleep(1)


chrome_options = webdriver.ChromeOptions()
# Keep the browser open if the script finishes or crashes.
# If True, you need to *manually* QUIT Chrome before you re-run the script.
chrome_options.add_experimental_option("detach", True)
user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
driver = webdriver.Chrome(options=chrome_options)
driver.get(GYM_URL)

wait = WebDriverWait(driver, 2)
def login():
    login_btn = wait.until(ec.element_to_be_clickable((By.ID, "login-button")))
    login_btn.click()

    email_input = wait.until(ec.presence_of_element_located((By.ID, "email-input")))
    email_input.clear()
    email_input.send_keys(ACCOUNT_EMAIL)

    password_input = driver.find_element(By.ID, "password-input")
    password_input.clear()
    password_input.send_keys(ACCOUNT_PASSWORD)

    submit_btn = driver.find_element(By.ID, "submit-button")
    submit_btn.click()

    wait.until(ec.presence_of_element_located((By.ID, "schedule-page")))

retry(login,description="login")

class_cards = driver.find_elements(By.CSS_SELECTOR, "div[id^='class-card-']")

# ----------------  Step 5 - Add counters for your script to provide a summary  ----------------

# Counters for booked classes for the booking summary
booked_count = 0
waitlist_count = 0
already_booked_count = 0

processed_classes = []

for card in class_cards:
    day_group = card.find_element(By.XPATH, "./ancestor::div[contains(@id, 'day-group-')]")
    day_title = day_group.find_element(By.TAG_NAME, "h2").text
    if "Tue" in day_title or "Thu" in day_title:
        time_text = card.find_element(By.CSS_SELECTOR, "p[id^='class-time-']").text
        if "6:00 PM" in time_text:
            class_name = card.find_element(By.CSS_SELECTOR, "h3[id^='class-name-']").text
            button = card.find_element(By.CSS_SELECTOR, "button[id^='book-button-']")

            # Increment the counter(s)
            class_info=f"{class_name} on {day_title}"


            if button.text == "Booked":
                print(f"✓ Already booked: {class_info}")
                processed_classes.append(f"[Booked] {class_info} ")
                already_booked_count += 1
            elif button.text == "Waitlisted":
                print(f"✓ Already on waitlist: {class_info}")
                processed_classes.append(f"[Waitlested] {class_info} ")
                already_booked_count += 1
            elif button.text == "Book Class":
                button.click()
                print(f"✓ Successfully booked: {class_info}")
                processed_classes.append(f"[New Booking] {class_info} ")
                booked_count += 1
                # Wait a moment for the button state to update
                time.sleep(0.5)
            elif button.text == "Join Waitlist":
                button.click()
                print(f"✓ Joined waitlist for: {class_info}")
                waitlist_count += 1
                processed_classes.append(f"[New Waitlist] {class_info} ")
                # Wait a moment for the button state to update
                time.sleep(0.5)
# We get the information from the My Bookings page.
time.sleep(5)
my_booking_link=driver.find_element(By.ID,value="my-bookings-link")
my_booking_link.click()
confirmed_bookings=driver.find_element(By.ID,value="confirmed-bookings-section")
confirmed_cards=confirmed_bookings.find_elements(By.CSS_SELECTOR,value="[id^='booking-card-booking_']")
card_text=[]
for confirmed_card in confirmed_cards:
    confirmed=confirmed_card.find_element(By.CSS_SELECTOR,value='p')
    card_text.append(confirmed.text)
    print(card_text)
infos= [item[6:-9] for item in card_text]
print(infos)
print(processed_classes)

# Print summary
print("\n--- BOOKING SUMMARY ---")
print(f"Classes booked: {booked_count}")
print(f"Waitlists joined: {waitlist_count}")
print(f"Already booked/waitlisted: {already_booked_count}")
print(f"Total Tuesday 6pm classes processed: {booked_count + waitlist_count + already_booked_count}")
print("\n")
print("--- DETAILED CLASS LIST ---")
for class_detail in processed_classes:
    print(f"     • {class_detail}")

# result=f"{}"

# Controlling Process
# We have to check the process class.
excepted=len(processed_classes)
found=0
try:
    print("\n")
    print("----VERIFICATION RESULT ----")
    for i in range(len(processed_classes)):
        if infos[i] in processed_classes[i]:
            found+=1

    if found==excepted:
        for j in range(len(processed_classes)):
            print(f"✓ Verified: {processed_classes[j][9:]}")
    else:
        print(f"Excepted: {excepted} bookings")
        print(f"Found: {found} bookings")
        print(f"❌ MISMATCH: Missing {abs(excepted-found)} bookings")

except NoSuchElementException:
    print("There is no element")
