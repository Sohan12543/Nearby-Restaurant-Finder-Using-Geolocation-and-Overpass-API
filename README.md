# 🍽️ Nearby Restaurant Finder Using Geolocation and Overpass API

A Python-based tool that fetches nearby restaurants based on user location (pincode) using geolocation and open-source APIs. Simulated ratings help users make better dining decisions.

---

## 📌 Features

- 🔍 Find restaurants within a user-defined radius
- 🌍 Uses OpenStreetMap data via Overpass API
- 📍 Converts pincode to latitude/longitude using Geopy
- ⭐ Simulates restaurant ratings (range: 3.0 to 5.0)
- 🧠 Simple, efficient, and lightweight – ideal for students and developers

---

## 🛠️ Tech Stack

- **Python**
- **Geopy** – for geocoding (pincode to coordinates)
- **Overpass API** – for querying OpenStreetMap data
- **Requests** – to handle API requests
- **Random** – to simulate ratings

---

## 🚀 How It Works

1. User enters a pincode and search radius (in km)
2. Pincode is geolocated using Nominatim via Geopy
3. Overpass API fetches restaurants within that radius
4. Each restaurant is assigned a random rating (3.0 - 5.0)
5. Top 10 restaurants are sorted and displayed by rating

---

## 📸 Sample Output

