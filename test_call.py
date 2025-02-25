# Download the helper library from https://www.twilio.com/docs/python/install
import os
from twilio.rest import Client

# Set environment variables for your credentials
# Read more at http://twil.io/secure

account_sid = "ACf2f82cefe27f700d90ae86116d795131"
auth_token = "fda3e389ae5a3c27c1f8bf2706db69af"
client = Client(account_sid, auth_token)

call = client.calls.create(
  url="https://handler.twilio.com/twiml/EH0d36635686b49a479cade8c0848a74d0",
  # url="https://balanced-frequently-civet.ngrok-free.app/twilio",
  to="+916367533582",
  from_="+16813223778"
)

print("Call intialized at Call SID : ", call.sid)