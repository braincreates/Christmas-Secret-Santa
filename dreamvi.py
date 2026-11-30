import smtplib
import getpass
import random
from email.message import EmailMessage

HOST = "smtp.gmail.com"
PORT = 587

email = "ninjaphilip92@gmail.com"   
password = getpass.getpass("enter app password: ")

receiver = {
    "janet": "ochejanet04@gmail.com",
    "david": "davidoche04@gmail.com",
    "dad": "godwin.oche@bogobeverages.com",
    "mom": "ebyyu@yahoo.com",
    "godwin": "ochewin568@gmail.com",
    "brian": "ochebrian70@gmail.com",
}

names = list(receiver.keys())


while True:
    shuffled = names[:]
    random.shuffle(shuffled)
    if all(giver != target for giver, target in zip(names, shuffled)):
        break

server = smtplib.SMTP(HOST, PORT)
server.ehlo()
server.starttls()
server.ehlo()
server.login(email, password)

for giver, target in zip(names, shuffled):
    msg = EmailMessage()
    msg["From"] = email
    msg["To"] = receiver[giver]
    msg["Subject"] = "Secret Santa"
    msg.set_content(f"{giver.title()}, you are gifting {target.title()}!")
    server.send_message(msg)
    print(f"Sent to {giver}")

server.quit()