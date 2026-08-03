from outletos import Client

TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJwaG9uZSI6IiIsInJvbGUiOiJ1c2VyIiwiZXBvY2giOjAsInN1YiI6IjE4NTkiLCJpYXQiOjE3ODU3ODczNDQsImV4cCI6MTc4NTg3Mzc0NH0.wI_PYIiubviU-s4izs-YbdwyLnfBIqzJOVRpc4qIcp0"

client = Client(TOKEN)

state = client.state()

device = state.devices[0]

print(device.monitor.power)

print(device.server.power)

print(device.outlet("SERVER").energy)

print(device.outlet(2).state)
