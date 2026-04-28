import requests, random, string, time, os

# تنظيف الشاشة عند التشغيل
os.system('clear')

# واجهة الأداة الاحترافية (Banner)
print("\033[1;32m")
print("      _    ____  ____  _     _____ ")
print("     / \  |  _ \|  _ \| |   | ____|")
print("    / _ \ | |_) | |_) | |   |  _|  ")
print("   / ___ \|  __/|  __/| |___| |___ ")
print("  /_/   \_\_|   |_|   |_____|_____|")
print("\n    TIKTOK HUNTER BY: ABO EL-HACK")
print("   --------------------------------")
print("   مطور الأداة: أبو الهاك")
print("   --------------------------------")
print("\033[0m")

def check():
    ch = string.ascii_lowercase
    nm = string.digits
    # نمط رباعي مع نقطة لزيادة فرصة الصيد
    user = random.choice(ch) + random.choice(ch) + "." + random.choice(nm)
    
    url = f"https://www.tiktok.com/@{user}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }
    
    try:
        r = requests.get(url, headers=headers, timeout=5)
        if r.status_code == 404:
            print(f"\033[1;32m [+] متاح يا وحش : {user} \033[0m")
            # حفظ الصيد في ملف نصي
            with open("available.txt", "a") as f:
                f.write(user + "\n")
        else:
            print(f"\033[1;31m [-] محجوز : {user} \033[0m")
    except:
        pass

# بدء الفحص المستمر
while True:
    check()
    time.sleep(1.2) # تأخير بسيط لتجنب حظر الأي بي
