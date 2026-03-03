import subprocess
import sys
import time
import tkinter as tk
from tkinter import messagebox, ttk
import threading
import os
import urllib.request
import zipfile
import shutil

# =============================================
# Auto-install required packages
# =============================================
def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package, "--quiet"])

try:
    from selenium import webdriver
except ImportError:
    print("Installing selenium...")
    install("selenium")
    from selenium import webdriver

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# =============================================
# CONFIG
# =============================================
CHROMEDRIVER_URL = "https://storage.googleapis.com/chrome-for-testing-public/145.0.7632.117/win64/chromedriver-win64.zip"
DRIVER_DIR = os.path.join(os.path.expanduser("~"), "chromedriver_145")
DRIVER_PATH = os.path.join(DRIVER_DIR, "chromedriver.exe")
SESSION_PATH = os.path.join(os.path.expanduser("~"), "whatsapp_bot_profile")

stop_flag = False
driver = None


# =============================================
# CHROMEDRIVER SETUP
# =============================================
def get_chromedriver():
    if os.path.exists(DRIVER_PATH):
        return DRIVER_PATH
    os.makedirs(DRIVER_DIR, exist_ok=True)
    zip_path = os.path.join(DRIVER_DIR, "chromedriver.zip")
    status_label.config(text="⬇️ Downloading ChromeDriver... please wait")
    urllib.request.urlretrieve(CHROMEDRIVER_URL, zip_path)
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(DRIVER_DIR)
    extracted = os.path.join(DRIVER_DIR, "chromedriver-win64", "chromedriver.exe")
    shutil.move(extracted, DRIVER_PATH)
    os.remove(zip_path)
    return DRIVER_PATH


def create_driver(minimized=False):
    options = Options()
    options.add_argument(f"--user-data-dir={SESSION_PATH}")
    options.add_argument("--profile-directory=Default")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-background-networking")
    options.add_argument("--disable-default-apps")
    options.add_argument("--disable-sync")
    options.add_argument("--disable-translate")
    options.add_argument("--mute-audio")
    options.add_argument("--no-first-run")
    options.add_argument("--window-size=1920,1080")
    options.add_argument(
        "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/145.0.7632.117 Safari/537.36"
    )
    if minimized:
        options.add_argument("--window-position=-32000,-32000")
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    service = Service(executable_path=get_chromedriver())
    return webdriver.Chrome(service=service, options=options)


# =============================================
# LOGIN
# =============================================
def login_whatsapp():
    global driver
    status_label.config(text="Opening WhatsApp Web...")
    try:
        driver = create_driver(minimized=False)
        driver.set_window_position(100, 100)
        driver.get("https://web.whatsapp.com")
        status_label.config(text="📱 Log in if needed, then press ▶ Send Messages to start.")
    except Exception as e:
        messagebox.showerror("Login Error", f"Failed to open browser:\n{e}")
        status_label.config(text="❌ Login failed.")


# =============================================
# SEND MESSAGES
# =============================================
def send_messages():
    global stop_flag, driver

    phone_numbers = entry_numbers.get("1.0", "end-1c").splitlines()

    messages = []
    for i in range(notebook.index("end")):
        message = message_tabs[i].get("1.0", "end-1c").strip()
        if message:
            messages.append(message)

    try:
        delay_between_messages = int(delay_entry.get())
        wait_time = int(wait_time_entry.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for delays.")
        return

    if not phone_numbers or not messages:
        messagebox.showerror("Input Error", "Please enter at least one phone number and one message.")
        return

    try:
        global driver
        stop_flag = False
        status_label.config(text="Opening WhatsApp...")

        # Always open fresh Chrome on Send
        try:
            if driver is not None:
                driver.quit()
        except:
            pass
        driver = None

        d = create_driver(minimized=False)
        driver = d
        d.set_window_position(100, 100)
        d.get("https://web.whatsapp.com")
        status_label.config(text="⏳ Loading WhatsApp... please wait")
        time.sleep(wait_time)

        # Hide Chrome and start sending
        d.set_window_position(-32000, -32000)
        status_label.config(text="Chrome hidden — sending in background...")

        for i, number in enumerate(phone_numbers):
            if stop_flag:
                status_label.config(text="Process stopped.")
                break

            number = number.strip()
            if not number:
                continue
            if not number.startswith('+'):
                status_label.config(text=f"Skipping {number} — missing country code (+).")
                continue

            message = messages[i % len(messages)]

            try:
                encoded_message = message.replace(" ", "%20").replace("\n", "%0A")
                url = f"https://web.whatsapp.com/send?phone={number}&text={encoded_message}"
                d.get(url)
                time.sleep(wait_time)

                sent = False

                try:
                    send_btn = WebDriverWait(d, 15).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[aria-label="Send"]'))
                    )
                    send_btn.click()
                    sent = True
                except:
                    pass

                if not sent:
                    try:
                        msg_box = WebDriverWait(d, 15).until(
                            EC.presence_of_element_located(
                                (By.CSS_SELECTOR, 'div[contenteditable="true"][data-tab="10"]')
                            )
                        )
                        msg_box.send_keys(Keys.ENTER)
                        sent = True
                    except:
                        pass

                if not sent:
                    try:
                        send_btn = WebDriverWait(d, 10).until(
                            EC.element_to_be_clickable((By.XPATH, '//*[@data-icon="send"]'))
                        )
                        send_btn.click()
                        sent = True
                    except:
                        pass

                if sent:
                    status_label.config(text=f"✅ Message sent to {number}")
                else:
                    screenshot_path = os.path.join(os.path.expanduser("~"), "whatsapp_debug.png")
                    d.save_screenshot(screenshot_path)
                    status_label.config(text=f"❌ Could not send to {number}. Debug screenshot saved to home folder.")

                time.sleep(delay_between_messages)

            except Exception as e:
                status_label.config(text=f"❌ Failed for {number}: {str(e)[:80]}")
                time.sleep(3)
                continue

        if not stop_flag:
            status_label.config(text="✅ All messages sent successfully!")
            try:
                d.quit()
            except:
                pass

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
        status_label.config(text="❌ Error occurred during sending.")


# =============================================
# TAB HELPERS
# =============================================
def add_tab():
    new_tab = tk.Text(notebook, height=5, width=40)
    notebook.add(new_tab, text=f"Message {notebook.index('end') + 1}")
    message_tabs.append(new_tab)


def delete_tab():
    current_tab_index = notebook.index(notebook.select())
    if notebook.index("end") > 1:
        notebook.forget(current_tab_index)
        message_tabs.pop(current_tab_index)


def stop_sending():
    global stop_flag
    stop_flag = True


# =============================================
# MAIN WINDOW
# =============================================
root = tk.Tk()
root.title("WhatsApp Bulk Sender")

main_frame = tk.Frame(root)
main_frame.grid(row=0, column=0, padx=10, pady=10)

tk.Label(main_frame, text="Enter Phone Numbers (one per line):").grid(row=0, column=0, padx=10, pady=5, sticky='w')
entry_numbers = tk.Text(main_frame, height=10, width=30)
entry_numbers.grid(row=1, column=0, padx=10, pady=5, sticky='n')

notebook_frame = tk.Frame(main_frame)
notebook_frame.grid(row=0, column=1, rowspan=2, padx=10, pady=5, sticky='n')

tk.Label(notebook_frame, text="Messages").pack(side=tk.TOP)
notebook = ttk.Notebook(notebook_frame)
notebook.pack(side=tk.TOP, padx=10, pady=5)
message_tabs = []
add_tab()

button_frame = tk.Frame(notebook_frame)
button_frame.pack(side=tk.TOP, pady=5)
tk.Button(button_frame, text="+", command=add_tab, width=3).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Delete", command=delete_tab, width=6).grid(row=0, column=1, padx=5)

delay_frame = tk.Frame(main_frame)
delay_frame.grid(row=2, column=0, columnspan=2, pady=10)

tk.Label(delay_frame, text="Delay Between Messages (seconds):").grid(row=0, column=0, padx=10, pady=5, sticky='e')
delay_entry = tk.Entry(delay_frame)
delay_entry.grid(row=0, column=1, padx=10, pady=5, sticky='w')
delay_entry.insert(0, "8")

tk.Label(delay_frame, text="Wait Time to Load WhatsApp (seconds):").grid(row=1, column=0, padx=10, pady=5, sticky='e')
wait_time_entry = tk.Entry(delay_frame)
wait_time_entry.grid(row=1, column=1, padx=10, pady=5, sticky='w')
wait_time_entry.insert(0, "10")

btn_frame = tk.Frame(main_frame)
btn_frame.grid(row=3, column=0, columnspan=2, pady=10)

tk.Button(btn_frame, text="🔑 Login (Scan QR)", command=lambda: threading.Thread(target=login_whatsapp).start(),
          bg="#075E54", fg="white", width=18).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="▶ Send Messages", command=lambda: threading.Thread(target=send_messages).start(),
          bg="#25D366", fg="white", width=18).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="⛔ Stop", command=stop_sending,
          fg="red", width=10).grid(row=0, column=2, padx=5)

status_label = tk.Label(main_frame, text="", fg="green", wraplength=500)
status_label.grid(row=4, column=0, columnspan=2)

root.mainloop()
