from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Outlet:
    id: int
    name: str
    state: str
    power: float
    energy: int
    alarm: Optional[str]


@dataclass
class Total:
    power: float
    energy: int


@dataclass
class Device:
    id: str
    mac: str
    name: str
    online: bool
    rssi: int
    ssid: str
    firmware: str
    subscription_active: bool
    total: Total
    outlets: dict[int, Outlet]

    def __post_init__(self):
        for outlet in self.outlets.values():

            attr = (
                outlet.name.lower()
                .replace(" ", "_")
                .replace("-", "_")
            )

            if attr.isidentifier():
                setattr(self, attr, outlet)

    def outlet(self, key):
        if isinstance(key, int):
            return self.outlets[key]

        key = key.lower()

        for outlet in self.outlets.values():
            if outlet.name.lower() == key:
                return outlet

        raise KeyError(key)


@dataclass
class User:
    id: int
    phone: Optional[str]
    email: Optional[str]
    name: str
    role: str
    has_password: bool


@dataclass
class State:
    devices: list[Device]
    user: User
