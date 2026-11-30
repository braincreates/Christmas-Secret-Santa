import smtplib
import getpass
import random
from email.message import EmailMessage
#gmail smtp server and port
HOST = "smtp.gmail.com"
PORT = 587
# replace with email and whatever password you use for your email account. If you have 2FA enabled, you will need to generate an app password for this to work.
email = "example@gmail.com"   
password = getpass.getpass("enter app password: ")
#DICTIONARY OF RECEIVERS key: name, value: email
receiver = { 
    "name1": "example1@gmail.com",
    "name2": "example2@gmail.com",
    "name3": "example3@gmail.com",
    "name4": "example4@gmail.com",
    "name5": "example5@gmail.com",
    "name6": "example6@gmail.com",
} 
# list of names to be shuffled and assigned to each other. The keys of the receiver dictionary are used here.
names = list(receiver.keys())

# loop to shuffle names until no one is assigned to themselves
while True:
    shuffled = names[:]
    random.shuffle(shuffled)
    if all(giver != target for giver, target in zip(names, shuffled)):# if all names are not assigned to themselves, break the loop
        break
# connect to the smtp server and send the emails
server = smtplib.SMTP(HOST, PORT)
server.ehlo()
server.starttls()
server.ehlo()
server.login(email, password)
# using mail library to send the emails. The email is sent to the receiver's email address with the subject "Secret Santa" and the content of the email is the name of the person they are gifting to.
for giver, target in zip(names, shuffled):
    msg = EmailMessage()
    msg["From"] = email
    msg["To"] = receiver[giver]
    msg["Subject"] = "Secret Santa"
    msg.set_content(f"{giver.title()}, you are gifting {target.title()}!")
    server.send_message(msg)
    print(f"Sent to {giver}")

server.quit()