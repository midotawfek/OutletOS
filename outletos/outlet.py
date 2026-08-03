from __future__ import annotations


class Outlet:
    def __init__(
        self,
        client,
        device_id: str,
        outlet_id: int,
        name: str,
        state: str,
        power: float,
        energy: int,
        alarm,
    ):
        self._client = client
        self.device_id = device_id

        self.id = outlet_id
        self.name = name
        self.state = state
        self.power = power
        self.energy = energy
        self.alarm = alarm

    def on(self):
        return self._client.turn_on(
            self.device_id,
            self.id,
        )

    def off(self):
        return self._client.turn_off(
            self.device_id,
            self.id,
        )

    def __repr__(self):
        return (
            f"<Outlet "
            f"{self.id} "
            f"{self.name!r} "
            f"{self.state}>"
        )
