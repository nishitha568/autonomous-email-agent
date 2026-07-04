from agents.classifier import classify_email
from agents.responder import generate_reply

email = "Can we schedule a meeting tomorrow?"

category = classify_email(email)
reply = generate_reply(category)

print("Email:", email)
print("Category:", category)
print("Reply:", reply)

