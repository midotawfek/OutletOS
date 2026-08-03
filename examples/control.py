from outletos import Client

TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJwaG9uZSI6IiIsInJvbGUiOiJ1c2VyIiwiZXBvY2giOjAsInN1YiI6IjE4NTkiLCJpYXQiOjE3ODU3ODczNDQsImV4cCI6MTc4NTg3Mzc0NH0.wI_PYIiubviU-s4izs-YbdwyLnfBIqzJOVRpc4qIcp0"

DEVICE = "ASN_CSE-D-011cf2cc68-MTAP"

client = Client(TOKEN)

print(client.turn_off(DEVICE, 2))
print(client.turn_on(DEVICE, 2))
