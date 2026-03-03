# 📱 WhatsApp Bulk Sender

A desktop app to send bulk WhatsApp messages automatically using WhatsApp Web — runs silently in the background without taking over your screen.

---

## ✨ Features

- Send messages to multiple phone numbers at once
- Multiple message templates with tab support (cycles through messages)
- Runs Chrome hidden in the background while sending
- Saves WhatsApp login session — scan QR only once
- Auto-downloads the correct ChromeDriver for your Chrome version
- Adjustable delay between messages and page load wait time
- Stop sending at any time

---

## 🖥️ Requirements

- Windows 10 or 11 (64-bit)
- Python 3.8 or higher → https://www.python.org/downloads/
- Google Chrome version **145** → https://www.google.com/chrome/
- Internet connection

---

## 🚀 Installation & Running from Source

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/whatsapp-bulk-sender.git
cd whatsapp-bulk-sender
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
python whatsapp_sender.py
```

> Note: ChromeDriver is downloaded automatically on first run. No manual setup needed.

---

## 📦 Build as EXE (Windows)

To create a standalone `.exe` that works without Python installed:

**1. Make sure both files are in the same folder:**
- `whatsapp_sender.py`
- `build_exe.bat`

**2. Right-click `build_exe.bat` → Run as Administrator**

**3. Wait 1–2 minutes**

**4. Your EXE will appear in the `dist` folder:**
```
dist\WhatsApp Sender.exe
```

---

## 📖 How to Use

### First Time
1. Open the app
2. Click **🔑 Login (Scan QR)**
3. A Chrome window opens — scan the QR code with your phone
4. Your session is saved — you won't need to scan again

### Sending Messages
1. Enter phone numbers in the left box — one per line, with country code
   ```
   +201012345678
   +447911123456
   +12025551234
   ```
2. Type your message(s) in the Messages tabs
   - Use the **+** button to add more message templates
   - Messages cycle through each number automatically
3. Set your delays:
   - **Delay Between Messages** — wait time between each number (default: 8s)
   - **Wait Time to Load WhatsApp** — time to load each chat page (default: 10s)
4. Click **▶ Send Messages**
   - Chrome opens, loads WhatsApp, then hides itself
   - Sending happens fully in the background
5. Click **⛔ Stop** at any time to cancel

---

## ⚠️ Important Notes

- Phone numbers **must include the country code** starting with `+`
- Do **not** close the app while sending is in progress
- WhatsApp may limit bulk messaging — use reasonable delays (8–15 seconds recommended)
- This tool uses WhatsApp Web and is not affiliated with WhatsApp or Meta

---

## 📁 Project Structure

```
whatsapp-bulk-sender/
│
├── whatsapp_sender.py   # Main application
├── requirements.txt     # Python dependencies
├── build_exe.bat        # Script to build Windows EXE
└── README.md            # This file
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---|---|
| Chrome crashes on start | Make sure Chrome 145 is installed |
| QR code asks for Chrome update | Clear the session folder: `C:\Users\YourName\whatsapp_bot_profile` |
| Send button not found | Increase the "Wait Time to Load WhatsApp" to 15+ seconds |
| Messages not sending | Make sure you are logged in before pressing Send |

---

## 📜 License

MIT License — free to use, modify, and distribute.
