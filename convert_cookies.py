import pickle

cookies = []

with open("C:\\TiktokAutoUploader\\tiktok_cookies.txt", "r") as f:
    for line in f:
        if line.startswith("#") or line.strip() == "":
            continue
        parts = line.strip().split("\t")
        if len(parts) < 7:
            continue
        cookie = {
            "domain": parts[0],
            "httpOnly": parts[3] == "TRUE",
            "path": parts[2],
            "secure": parts[3] == "TRUE",
            "expires": int(parts[4]),
            "name": parts[5],
            "value": parts[6]
        }
        cookies.append(cookie)

pickle.dump(cookies, open("C:\\TiktokAutoUploader\\CookiesDir\\sonicbilllioner.cookie","wb"))
print("Cookies saved successfully!")
