raw_stations = [ 
{"station_code": "S301", "type": "fast", "price_per_kwh": 5000, "status": "available"}, 
{"station_code": " s101 ", "type": "normal", "price_per_kwh": 3000, "status": "available"}, 
{"station_code": "S202", "type": "ultra_fast", "price_per_kwh": 7000, "status": 
"occupied"}, 
{"station_code": "S102", "type": "normal", "price_per_kwh": 3200, "status": 
"maintenance"}, 
{"station_code": "S302", "type": "fast", "price_per_kwh": 5500, "status": "available"} 
]
def clean_and_validate_stations():
    cleaned_stations = []
    for station in raw_stations:
        station_code = station["station_code"].strip().upper()
        if station_code.startswith("S") and len(station_code) > 1 and station_code[1:].isdigit():
            station["station_code"] = station_code
            cleaned_stations.append(station)
    return cleaned_stations

def search_stations(max_price, status=None):
    filtered_stations = []
    for station in clean_and_validate_stations():
        if station["price_per_kwh"] <= max_price:
            if status is None or station["status"] == status:
                filtered_stations.append(station)
    return filtered_stations

def sort_stations_by_price_desc(stations_list):
    n = len(stations_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if stations_list[j]["price_per_kwh"] < stations_list[j + 1]["price_per_kwh"]:
                stations_list[j], stations_list[j + 1] = stations_list[j + 1], stations_list[j]
    return stations_list