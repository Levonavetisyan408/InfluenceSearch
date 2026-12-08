import ipaddress
import os
import requests
from pymongo import MongoClient


class Data:
    def __init__(self, flask_request):
        mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        self.client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        self.db = self.client["users"]
        self.collection = self.db["visitors"]

    
        forwarded_for = flask_request.headers.get("X-Forwarded-For", "")
        self.user_ip = (
            forwarded_for.split(",")[0].strip()
            if forwarded_for
            else flask_request.remote_addr
        )

        self.user_agent = flask_request.headers.get("User-Agent")
        self.referrer = flask_request.headers.get("Referer")

        self.country = None
        self.region = None
        self.city = None
        self._get_location()

        self.base_data = {
            "User Ip": self.user_ip,
            "User agent": self.user_agent,
            "Referer": self.referrer,
            "Country": self.country,
            "Region": self.region,
            "City": self.city,
        }

    def _get_location(self):
        try:
            ip = ipaddress.ip_address(self.user_ip)
            if not ip.is_global:
                return

            response = requests.get(
                f"http://ip-api.com/json/{self.user_ip}",
                params={"fields": "status,country,regionName,city"},
                timeout=3,
            )
            response.raise_for_status()
            location = response.json()

            if location.get("status") == "success":
                self.country = location.get("country")
                self.region = location.get("regionName")
                self.city = location.get("city")
        except (ValueError, requests.RequestException):
            pass

    def save_visitor(self):
        return self.collection.insert_one(self.base_data)