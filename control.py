#!/usr/bin/env python3

import sys
from outletos import Client

# ======== عدل دول ========
TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJwaG9uZSI6IiIsInJvbGUiOiJ1c2VyIiwiZXBvY2giOjAsInN1YiI6IjE4NTkiLCJpYXQiOjE3ODU3ODczNDQsImV4cCI6MTc4NTg3Mzc0NH0.wI_PYIiubviU-s4izs-YbdwyLnfBIqzJOVRpc4qIcp0"
DEVICE_ID = "ASN_CSE-D-011cf2cc68-MTAP"
# =========================


def usage():
    print("""
Usage:

python3 control.py state

python3 control.py on 1
python3 control.py off 1

python3 control.py on SERVER
python3 control.py off "tv headend"
""")
    sys.exit(1)


client = Client(TOKEN)


def get_device():
    return client.state().devices[0]


def outlet_number(device, value):

    if value.isdigit():
        return int(value)

    value = value.lower()

    for outlet in device.outlets.values():
        if outlet.name.lower() == value:
            return outlet.id

    raise SystemExit(f"Outlet '{value}' not found")


if len(sys.argv) < 2:
    usage()

cmd = sys.argv[1].lower()

if cmd == "state":

    device = get_device()

    print()
    print(device.name)
    print("-" * 50)

    for outlet in device.outlets.values():
        print(
            f"{outlet.id:<2} "
            f"{outlet.name:<15} "
            f"{outlet.state.upper():<4} "
            f"{outlet.power:>6}W"
        )

    print("-" * 50)
    print("Total:", device.total.power, "W")
    print()

elif cmd in ("on", "off"):

    if len(sys.argv) != 3:
        usage()

    device = get_device()

    outlet = outlet_number(device, sys.argv[2])

    if cmd == "on":
        print(client.turn_on(DEVICE_ID, outlet))
    else:
        print(client.turn_off(DEVICE_ID, outlet))

else:
    usage()
