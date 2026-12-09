
import smtplib

sender = "keshavgagrani009@gmail.com"
receiver = "kgagrani4@gmail.com"

# Use your Gmail App Password
password = "YOUR_APP_PASSWORD"

message = """Subject: Test Email

Hello World
"""

try:
    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(sender, password)

    server.sendmail(sender, receiver, message)

    server.quit()

    print("Email sent successfully!")

except Exception as e:
    print("Error:", e)
