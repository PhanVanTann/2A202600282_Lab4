from langchain_core.tools import tool

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1450000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2800000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1200000, "class": "economy"},
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2100000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1350000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1100000, "class": "economy"},
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1600000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1300000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3200000, "class": "business"},
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1300000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780000, "class": "economy"},
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1100000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650000, "class": "economy"},
    ],
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1800000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1200000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350000, "area": "An Thượng", "rating": 4.7},
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3500000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1500000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200000, "area": "Dương Đông", "rating": 4.5},
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2800000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1400000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180000, "area": "Quận 1", "rating": 4.6},
    ],
}

@tool
def search_flights(origin: str, destination: str) -> str:
    """Search for available flights between two cities, including return flights."""
    try:
        # validate input
        if not origin or not destination:
            return " Origin and destination cannot be empty."

        origin = origin.strip().title()
        destination = destination.strip().title()

        key = (origin, destination)
        reverse_key = (destination, origin)

        result = ""

        # Outbound flights
        if key in FLIGHTS_DB:
            flights = FLIGHTS_DB[key]
            if flights:
                result += f"✈️ Outbound flights from {origin} to {destination}:\n"
                for flight in flights:
                    airline = flight.get("airline", "Unknown airline")
                    departure = flight.get("departure", "N/A")
                    arrival = flight.get("arrival", "N/A")
                    price = flight.get("price", "N/A")
                    seat_class = flight.get("class", "N/A")
                    result += (
                        f"- {airline}: departs {departure}, "
                        f"arrives {arrival}, price {price}, class {seat_class}\n"
                    )
                result += "\n"

        # Return flights
        if reverse_key in FLIGHTS_DB:
            flights = FLIGHTS_DB[reverse_key]
            if flights:
                result += f"✈️ Return flights from {destination} to {origin}:\n"
                for flight in flights:
                    airline = flight.get("airline", "Unknown airline")
                    departure = flight.get("departure", "N/A")
                    arrival = flight.get("arrival", "N/A")
                    price = flight.get("price", "N/A")
                    seat_class = flight.get("class", "N/A")
                    result += (
                        f"- {airline}: departs {departure}, "
                        f"arrives {arrival}, price {price}, class {seat_class}\n"
                    )
                result += "\n"

        if not result:
            return f"No flights found between {origin} and {destination}."

        return result.strip()

    except Exception as e:
        return f" Error searching flights: {str(e)}"

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """Search for hotels in a city under a specified price per night."""
    try:
        # validate input
        if not city:
            return " City cannot be empty."

        city = city.strip().title()

        if city not in HOTELS_DB:
            return f" No hotels found in {city}."

        # lọc + sort theo rating cao nhất
        hotels = [
            h for h in HOTELS_DB[city]
            if h.get("price_per_night", float("inf")) <= max_price_per_night
        ]

        if not hotels:
            return f" No hotels found in {city} under {max_price_per_night} VND per night."

        # sort đúng (rating cao → thấp)
        hotels = sorted(hotels, key=lambda x: x.get("rating", 0), reverse=True)

        result = f" Hotels in {city} under {max_price_per_night} VND/night:\n"

        for hotel in hotels:
            name = hotel.get("name", "Unknown")
            stars = hotel.get("stars", "N/A")
            price = hotel.get("price_per_night", "N/A")
            area = hotel.get("area", "N/A")
            rating = hotel.get("rating", "N/A")

            result += (
                f"- {name}: {stars}, {price} VND/night, "
                f"area: {area}, rating: {rating}\n"
            )

        return result

    except Exception as e:
        return f" Error searching hotels: {str(e)}"
   
@tool
def calculate_budget(total_budget: int, expenses_str: str) -> str:
    """Calculate remaining budget after expenses. expenses_str format: 'item1: cost1, item2: cost2, ...'"""
    try:
        expenses = {}
        
        if not expenses_str.strip():
            return " Expenses string is empty. Please provide data like: 'hotel: 500000, food: 200000'"

        items = expenses_str.split(",")

        for item in items:
            if ":" not in item:
                return f" Invalid format: '{item}'. Expected 'name: cost'"

            name, cost = item.split(":", 1)

            name = name.strip()
            cost = cost.strip()

            if not cost.isdigit():
                return f" Invalid cost for '{name}': must be a number"

            expenses[name] = int(cost)

        total_expenses = sum(expenses.values())
        remaining_budget = total_budget - total_expenses

        result = f"Total budget: {total_budget} VND\n"
        result += "Expenses:\n"

        for name, cost in expenses.items():
            result += f"- {name}: {cost} VND\n"

        result += f"Total expenses: {total_expenses} VND\n"
        result += f"Remaining budget: {remaining_budget} VND\n"

        if remaining_budget < 0:
            result += f" Over budget by {-remaining_budget} VND! Please adjust your plan.\n"

        return result

    except Exception as e:
        return f" Error processing budget: {str(e)}"