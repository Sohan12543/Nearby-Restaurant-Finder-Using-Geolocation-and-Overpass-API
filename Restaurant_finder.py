import requests
from geopy.geocoders import Nominatim
import random

def get_user_location():
    """
    Get the user's latitude and longitude using their pincode.
    """
    geolocator = Nominatim(user_agent="restaurant-finder")
    pincode = input("Enter your pincode: ")
    location = geolocator.geocode({"postalcode": pincode})
    if location:
        print(f"Detected location: {location.address}")
        return location.latitude, location.longitude
    else:
        print("Unable to find location. Please check your pincode.")
        return None

def find_restaurants(lat, lng, radius):
    """
    Fetch nearby restaurants with addresses and simulated ratings using Overpass API.
    """
    overpass_url = "http://overpass-api.de/api/interpreter"
    overpass_query = f"""
    [out:json];
    node
      ["amenity"="restaurant"]
      (around:{radius},{lat},{lng});
    out;
    """
    response = requests.get(overpass_url, params={"data": overpass_query})
    if response.status_code == 200:
        data = response.json()
        restaurants = []
        for element in data.get("elements", []):
            name = element.get("tags", {}).get("name", "Unknown")
            street = element.get("tags", {}).get("addr:street", "Street not available")
            city = element.get("tags", {}).get("addr:city", "City not available")
            postcode = element.get("tags", {}).get("addr:postcode", "Postcode not available")
            address = f"{street}, {city}, {postcode}"
            rating = round(random.uniform(3.0, 5.0), 1)  # Generate a random rating between 3.0 and 5.0
            restaurants.append({"name": name, "address": address, "rating": rating})
        return restaurants
    else:
        print("Error fetching data from Overpass API.")
        return []

def main():
    """
    Main function to find restaurants based on user input and sort by rating.
    """
    user_location = get_user_location()
    if not user_location:
        return

    distance_km = float(input("Enter the maximum distance from you (in km): "))
    radius = int(distance_km * 1000)  # Convert kilometers to meters

    print("\nSearching for restaurants...\n")
    restaurants = find_restaurants(user_location[0], user_location[1], radius)

    if restaurants:
        # Sort the restaurants by rating in descending order
        restaurants.sort(key=lambda x: x['rating'], reverse=True)

        print("\nTop Restaurants Near You (Sorted by Rating):")
        for i, restaurant in enumerate(restaurants[:10], start=1):
            print(f"{i}. {restaurant['name']}")
            print(f"   Address: {restaurant['address']}")
            print(f"   Rating: {restaurant['rating']}⭐\n")
    else:
        print("No restaurants found within the specified radius.")

if _name_ == "_main_":
    main()