#!/usr/bin/env python3
"""Offline compatibility lookup for the four USB IDs confirmed in this release."""
import argparse
import re

SUPPORTED = {
    "2357:012d": "TP-Link Archer T3U",
    "2357:012e": "TP-Link Archer T3U Nano",
    "2c4e:010a": "Mercusys MA30N",
    "2357:011e": "TP-Link Archer T2U Nano",
}

def usb_id(value):
    value = value.strip().lower()
    m = re.fullmatch(r"([0-9a-f]{4}):([0-9a-f]{4})", value)
    if not m:
        m = re.search(r"vid_([0-9a-f]{4})&pid_([0-9a-f]{4})(?![0-9a-f])", value)
    if not m:
        raise ValueError("Indique VID:PID ou o ID de hardware do Windows.")
    return ":".join(m.groups())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hardware_id", help=r"ex. 2357:011e ou USB\VID_2357&PID_011E")
    args = parser.parse_args()
    try:
        ident = usb_id(args.hardware_id)
    except ValueError as exc:
        parser.error(str(exc))
    if ident in SUPPORTED:
        print(f"{ident} — {SUPPORTED[ident]}: listado como compatível nesta versão.")
        return 0
    print(f"{ident} — não consta da lista confirmada desta versão; não instale drivers por tentativa.")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
