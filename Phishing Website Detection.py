import tkinter as tk
from tkinter import messagebox
from urllib.parse import urlparse
import re

def detect_phishing():
    url = entry.get().strip()

    if not url:
        messagebox.showwarning("Warning", "Please enter a website URL.")
        return

    score = 0
    reasons = []

    if len(url) > 75:
        score += 1
        reasons.append("Very long URL")

    if "@" in url:
        score += 2
        reasons.append("@ symbol found")

    if "-" in urlparse(url).netloc:
        score += 1
        reasons.append("Hyphen in domain")

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 2
        reasons.append("IP address used instead of domain")

    if url.count("//") > 1:
        score += 1
        reasons.append("Multiple // found")

    if not url.startswith("https://"):
        score += 1
        reasons.append("Website is not using HTTPS")

    suspicious_words = [
        "login", "verify", "update", "secure", "banking",
        "account", "signin", "confirm", "wallet", "free", "gift"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 1
            reasons.append(f"Contains '{word}'")

    if score <= 2:
        result = "SAFE WEBSITE"
        color = "green"
    elif score <= 5:
        result = "SUSPICIOUS WEBSITE"
        color = "orange"
    else:
        result = "PHISHING WEBSITE"
        color = "red"

    output.config(
        text=f"Result: {result}\n\nRisk Score: {score}\n\nReasons:\n" +
             ("\n".join(reasons) if reasons else "No suspicious signs found."),
        fg=color
    )

root = tk.Tk()
root.title("Phishing Website Detection")
root.geometry("500x500")

title = tk.Label(root, text="Phishing Website Detector", font=("Arial", 16, "bold"))
title.pack(pady=10)

tk.Label(root, text="Enter Website URL:", font=("Arial", 12)).pack()

entry = tk.Entry(root, width=50, font=("Arial", 11))
entry.pack(pady=10)

tk.Button(root, text="Check Website", command=detect_phishing, bg="blue", fg="white").pack()

output = tk.Label(root, text="", font=("Arial", 11), justify="left", wraplength=450)
output.pack(pady=20)

root.mainloop()