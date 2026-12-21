import tkinter as tk
import requests

API_KEY = "069c7910eaacf2dfbae56c7c78219ebc"

def get_weather():
    city = city_entry.get()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        data = requests.get(url).json()

        if str(data.get("cod")) == "200":
            temp = data["main"]["temp"]
            weather = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]

            result.config(
                text=f"City: {city}\n"
                     f"Temperature: {temp}°C\n"
                     f"Weather: {weather}\n"
                     f"Humidity: {humidity}%"
            )
        else:
            result.config(text="City not found!")

    except Exception as e:
        result.config(text=f"Error: {e}")

root = tk.Tk()
root.title("Weather Report App")
root.geometry("350x250")

tk.Label(root, text="Enter City Name", font=("Arial", 12)).pack(pady=10)

city_entry = tk.Entry(root, width=25)
city_entry.pack()

tk.Button(root, text="Get Weather", command=get_weather).pack(pady=10)

result = tk.Label(root, text="", font=("Arial", 11))
result.pack(pady=10)

root.mainloop()