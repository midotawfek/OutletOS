from __future__ import annotations

import requests

from .models import Outlet, Total, Device, User, State


class Client:
    def __init__(
        self,
        token: str,
        base_url: str = "https://toi.ommeq.com",
    ):
        self.base_url = base_url.rstrip("/")

        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {token}",
                "Accept": "application/json",
                "User-Agent": "OutletOS/0.1.0",
            }
        )

    def _get(self, path: str):
        url = f"{self.base_url}{path}"
        response = self.session.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    def _post(self, path: str):
        url = f"{self.base_url}{path}"
        response = self.session.post(url, timeout=10)
        response.raise_for_status()
        return response.json()

    def turn_on(self, device_id: str, outlet: int):
        return self._post(
            f"/api/device/{device_id}/outlet/{outlet}/on"
        )

    def turn_off(self, device_id: str, outlet: int):
        return self._post(
            f"/api/device/{device_id}/outlet/{outlet}/off"
        )

    def state(self) -> State:
        data = self._get("/api/state")

        devices = []

        for d in data["devices"]:

            outlets = {}

            for outlet_id, outlet in d["outlets"].items():

                outlet_name = d["outletNames"].get(outlet_id, f"Outlet {outlet_id}")

                outlets[int(outlet_id)] = Outlet(
                    id=int(outlet_id),
                    name=outlet_name,
                    state=outlet["state"],
                    power=outlet["power"],
                    energy=outlet["energy"],
                    alarm=outlet["alarm"],
                )

            device = Device(
                id=d["id"],
                mac=d["mac"],
                name=d["name"],
                online=d["online"],
                rssi=d["rssi"],
                ssid=d["ssid"],
                firmware=d["firmwareVersion"],
                subscription_active=d["subscriptionActive"],
                total=Total(
                    power=d["total"]["power"],
                    energy=d["total"]["energy"],
                ),
                outlets=outlets,
            )

            devices.append(device)

        u = data["user"]

        user = User(
            id=u["id"],
            phone=u["phone"],
            email=u["email"],
            name=u["name"],
            role=u["role"],
            has_password=u["hasPassword"],
        )

        return State(
            devices=devices,
            user=user,
        )
