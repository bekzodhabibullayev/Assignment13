import requests

print("                      Welcome to Air Quality program                      ")
print("---------------------------------------------------------------------------")

city = input("Type your city (e.g: Tashkent, Moscow, Seoul, Bishkek, Delhi...):").strip()
state = input("Type your State (e.g: Toshkent shahri, Moscow, Seoul, Bishkek, Delhi...): ").strip()
country = input("Country (e.g: Uzbekistan, Russia, South Korea, Kyrgyzstan, India ):").strip()

def get_data(city, state, country):
    url = "https://api.airvisual.com/v2/city"
    params = {"city": city, "state": state, "country": country, "key": "51a03195-5fb3-4f2a-9b25-008501f7d055"}
    try:
        response = requests.get(url , params=params)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"API Error.{response.status_code}. You might have missed input")
            return None
    except:
        print("Could not connect to the internet")
        return None
    
def get_flag(country_name):
    url = "https://countriesnow.space/api/v0.1/countries/flag/images"
    params = {"country": country_name}
    try:
        response = requests.post(url, json=params)
        if response.status_code == 200:
            data = response.json()
            return data["data"]["flag"] 
        return "Flag not found"
    except:
        return "Could not find flag"

def process_data(data, country):
        if data is None or data["status"] != "success":
            return None
        try:
            infos = data["data"]
            aqi = infos["current"]["pollution"]["aqius"]

            if aqi <= 50:
                type = "Good"
                advice = "Air is bombastic.You can enjoy your healthy lifestyle!"
            elif aqi <= 100:
                type = "Moderate"
                advice = "Air is moderate , but be careful!"
            elif aqi <= 150:
                type = "Unhealthy"
                advice = "Kids and elderlies should be careful!"
            elif aqi <= 200:
                type = "Very Unhealthy"
                advice = "Be extremely careful to your kids and elderlies!"
            else:
                type = "Hazardous"
                advice = "Hazardous! Stay Inside!"

            temperature = infos["current"]["weather"]["tp"]
            humidity = infos["current"]["weather"]["hu"]
            wind = infos["current"]["weather"]["ws"]

            fahren = (temperature*9/5) + 32
            flag_url = get_flag(country)

            result = {
                "aqi": aqi,         
                "type": type,        
                "advice": advice,    
                "temperature": temperature,
                "humidity": humidity,
                "wind": wind,
                "fahren": fahren,
                "flag": flag_url
            }
            return result
        except KeyError as e:
            print(f"Processing Error.Something is Missing {e}")
            return None

def display_results(results, city, state, country):
    if results:
        print()
        print("---------------------Result--------------------")
        print(f"Location:    {city.upper()}-{state.upper()}-{country.upper()}")
        print(f"AQI:         {results['aqi']} ({results['type']})")
        print(f"Advice:      {results['advice']}")
        print(f"Temperature: {results['temperature']}°C / {results['fahren']}°F")
        print(f"Humidity:    {results['humidity']}% | Wind: {results['wind']} m/s ")
        print(f"Flag Url:    {results['flag']}")
    
        try:
            with open("air_quality_report.csv", "w") as f:
                    f.write(f"----------------Result----------------\n")
                    f.write(f"Location: {city.upper()}-{state.upper()}-{country.upper()}\n")
                    f.write(f"AQI: {results['aqi']}\n")
                    f.write(f"Category: {results['type']}\n")
                    f.write(f"Advice: {results['advice']}\n")
                    f.write(f"Temperature: {results['temperature']} Celsius\n")
                    f.write(f"Humidity: {results['humidity']}%\n")
                    f.write(f"Wind: {results['wind']} m/s\n")

            print("Saved to air_quality_report.csv")
        except:
            print("Could not save file.")

    else:
        print("No results found.")

print("Fetching data from API...\n")

raw = get_data(city, state, country)
final = process_data(raw, country)
display_results(final, city, state, country)


