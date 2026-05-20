import os
import time
import requests

USERNAME = os.getenv("USERNAME")
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

CHECK_INTERVAL = 30


def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:
        requests.post(url, data=data, timeout=10)
    except Exception as e:
        print("Telegram error:", e)


def is_suspended(username):
    url = f"https://x.com/{username}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        r = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        text = r.text.lower()

        suspended_words = [
            "account suspended",
            "hesap askıya alındı"
        ]

        for word in suspended_words:
            if word in text:
                return True

        return False

    except Exception as e:
        print("Check error:", e)
        return True


def main():
    print("Monitor started...")

    was_suspended = is_suspended(USERNAME)

    while True:
        try:
            current = is_suspended(USERNAME)

            print(
                f"Checking @{USERNAME} | Suspended: {current}"
            )

            if was_suspended and not current:
                msg = (
                    f"🚨 @{USERNAME} hesabı aktif oldu!"
                )

                send_telegram(msg)

                print(msg)

            was_suspended = current

            time.sleep(CHECK_INTERVAL)

        except Exception as e:
            print("Loop error:", e)
            time.sleep(30)


if __name__ == "__main__":
    main()