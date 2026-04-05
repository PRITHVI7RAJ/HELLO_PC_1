import time
import datetime
import ctypes
import sys

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

if is_admin():
    current_time = datetime.datetime.now().strftime("%H:%M")
    stop_time = input("Enter time example:- [10:10]:- ")

    try:
        a = float(current_time.replace(":", "."))
        b = float(stop_time.replace(":", "."))
    except ValueError:
        print("Invalid time format. Use HH:MM")
        sys.exit(1)

    focus_time = round(b - a, 3)
    host_path = r'C:\Windows\System32\drivers\etc\hosts'
    redirect = '127.0.0.1'
    website_list = ["www.facebook.com", "facebook.com"]

    print(current_time)
    time.sleep(2)

    if current_time < stop_time:
        with open(host_path, "r+") as file:
            content = file.read()
            time.sleep(2)
            for website in website_list:
                if website not in content:
                    file.write(f"{redirect} {website}\n")
                    print("DONE")
                    time.sleep(1)
            print("FOCUS MODE TURNED ON !!!!")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        if current_time >= stop_time:
            with open(host_path, "r+") as file:
                content = file.readlines()
                file.seek(0)
                for line in content:
                    if not any(website in line for website in website_list):
                        file.write(line)
                file.truncate()

            print("Websites are unblocked !!")
            with open("focus.txt", "a") as file:
                file.write(f",{focus_time}")
            break
else:
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)