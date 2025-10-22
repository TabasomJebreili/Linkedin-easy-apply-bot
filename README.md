# LinkedIn Auto-Apply Bot

![Animation.gif](Animation.gif)

A Python Selenium script that automates the "Easy Apply" process for LinkedIn job postings.  
**For educational and personal learning purposes only.**

---

## ⚠️ Disclaimer

> This project is for **educational purposes only**.  
> Using automation tools on LinkedIn **may violate their Terms of Service** and could result in your account being restricted or banned.  
> The author is **not responsible** for any misuse or consequences.  
> **Never share your real credentials publicly.**

---

## Features

- Logs into LinkedIn using secure credentials from a `.env` file
- Scrolls through job postings and clicks the "Easy Apply" button automatically
- Handles phone number input and submits applications
- Includes error handling for changing HTML elements
- Closes or discards application modals as needed

## Setup

1. **Clone the repository**
2. **Create a `.env` file** with your credentials:
    ```
    EMAIL=your_email@example.com
    PASSWORD=your_password_here
    ```
3. **Install dependencies:**
    ```bash
    pip install selenium python-dotenv
    ```
4. **Download [ChromeDriver](https://chromedriver.chromium.org/downloads)** for your version of Chrome and add it to your PATH
5. **Run the script:**
    ```bash
    python main.py
    ```

## Notes

- This script will attempt to apply for jobs listed under "Easy Apply"
- You may need to update element selectors if LinkedIn's layout changes
- Always use with a test account, never your primary/professional account

## License

MIT

---

**Automate responsibly and always respect platform policies.**
