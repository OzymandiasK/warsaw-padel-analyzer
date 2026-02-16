import json

def generate_data():
    competitors = [
        {
            "name": "InterPadel Warszawa",
            "address": "Bokserska 66A, Warsaw",
            "lat": 52.1673,
            "lon": 20.9985,
            "district": "Mokotów",
            "courts_indoor": 11,
            "courts_outdoor": 0,
            "price_off_peak": 90,
            "price_prime_time": 160,
            "amenities": ["Parking", "Coaching", "Shop", "Locker Rooms", "Sauna"]
        },
        {
            "name": "Warsaw Padel Club",
            "address": "Annopol 3, Warsaw",
            "lat": 52.3021,
            "lon": 21.0345,
            "district": "Białołęka",
            "courts_indoor": 6,
            "courts_outdoor": 2,
            "price_off_peak": 80,
            "price_prime_time": 140,
            "amenities": ["Parking", "Coaching", "Bar"]
        },
        {
            "name": "ProPadel Warsaw",
            "address": "Jutrzenki 12, Warsaw",
            "lat": 52.1965,
            "lon": 20.9450,
            "district": "Włochy",
            "courts_indoor": 5,
            "courts_outdoor": 0,
            "price_off_peak": 85,
            "price_prime_time": 150,
            "amenities": ["Parking", "Coaching", "Shop"]
        },
        {
            "name": "WTS DESKI",
            "address": "Generała Mariusza Zaruskiego 8, Warsaw",
            "lat": 52.2285,
            "lon": 21.0552,
            "district": "Śródmieście",
            "courts_indoor": 4,
            "courts_outdoor": 3,
            "price_off_peak": 90,
            "price_prime_time": 170,
            "amenities": ["Parking", "Coaching", "Restaurant", "Tennis"]
        },
        {
            "name": "Padel Sinus Warsaw",
            "address": "Wał Miedzeszyński 407, Warsaw",
            "lat": 52.2250,
            "lon": 21.0700,
            "district": "Praga-Południe",
            "courts_indoor": 4,
            "courts_outdoor": 0,
            "price_off_peak": 80,
            "price_prime_time": 140,
            "amenities": ["Parking", "Locker Rooms"]
        },
        {
            "name": "Padlovnia",
            "address": "Marywilska 44, Warsaw",
            "lat": 52.2950,
            "lon": 21.0150,
            "district": "Białołęka",
            "courts_indoor": 4,
            "courts_outdoor": 0,
            "price_off_peak": 85,
            "price_prime_time": 145,
            "amenities": ["Parking", "Coaching"]
        },
        {
            "name": "Padel4All",
            "address": "Rzeczna 6, Warsaw (environs)",
            "lat": 52.3200,
            "lon": 21.1100,
            "district": "Marki",
            "courts_indoor": 3,
            "courts_outdoor": 0,
            "price_off_peak": 75,
            "price_prime_time": 130,
            "amenities": ["Parking"]
        }
    ]

    with open("competitors.json", "w") as f:
        json.dump(competitors, f, indent=4)
    
    print("competitors.json generated successfully.")

if __name__ == "__main__":
    generate_data()
