#!/usr/bin/env python3
import argparse
import sys
import requests

def parse_args():
    parser = argparse.ArgumentParser(description="Emulator czujnika IoT.")
    parser.add_argument("url", type=str, help="Adres URL serwera (np. https://iot26z.mikrus.dev/)")
    parser.add_argument("-k", "--api-key", type=str, required=True, help="Klucz API czujnika (X-API-Key)")
    parser.add_argument("-v", "--value", type=float, default=25.0, help="Wartość pomiaru")
    parser.add_argument("-t", "--timestamp", type=str, default=None, help="Opcjonalny znacznik czasu ISO-8601 (np. 2026-12-25T12:00:00Z)")
    return parser.parse_args()

def main():
    args = parse_args()
    base_url = args.url.rstrip("/")
    service_url = base_url if base_url.endswith("/api") else f"{base_url}/api"

    headers = {
        "X-API-Key": args.api_key,
        "Content-Type": "application/json"
    }

    payload = {"value": args.value}
    if args.timestamp:
        payload["timestamp"] = args.timestamp

    print(f"Wysyłanie pomiaru do {service_url}/measurements...")

    try:
        res = requests.post(f"{service_url}/measurements", json=payload, headers=headers, timeout=10)
        if res.status_code in (200, 201):
            print(f"Pomiar ok (status {res.status_code})")
        else:
            print(f"Pomiar błąd (status {res.status_code}) - {res.text}")
    except requests.exceptions.RequestException as e:
        print(f"Błąd połączenia: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
