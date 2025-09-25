import requests
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


API_KEY = "ebfd6a7ae62080368e1ab510762cea27"

def get_weather():
    city = city_entry.get()
    if city == "":
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        weather_icon = data["weather"][0]["icon"]

        # Load weather icon from OpenWeatherMap
        icon_url = f"http://openweathermap.org/img/wn/{weather_icon}@2x.png"
        icon_image = Image.open(requests.get(icon_url, stream=True).raw)
        icon_image = icon_image.resize((80, 80), Image.Resampling.LANCZOS)
        icon_photo = ImageTk.PhotoImage(icon_image)

        # Keep reference to avoid garbage collection
        icon_label.config(image=icon_photo)
        icon_label.image = icon_photo

        result = (
            f"📍 Location: {city_name}, {country}\n"
            f"🌡️ Temperature: {temperature}°C\n"
            f"☁️ Condition: {weather.capitalize()}\n"
            f"💧 Humidity: {humidity}%\n"
            f"💨 Wind Speed: {wind_speed} m/s"
        )

        result_label.config(text=result)

    except requests.exceptions.HTTPError:
        messagebox.showerror("Error", "City not found or invalid API key.")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# GUI Setup
root = tk.Tk()
root.title("Weather App")
root.geometry("500x450")
root.resizable(False, False)
root.configure(bg="#e0f7fa")

# Entry Label
tk.Label(root, text="Enter City Name:", font=("Arial", 14), bg="#e0f7fa").pack(pady=10)

# Entry Box
city_entry = tk.Entry(root, width=30, font=("Arial", 14))
city_entry.pack()

# Get Weather Button
tk.Button(root, text="Get Weather", command=get_weather, font=("Arial", 14),
          bg="#0288d1", fg="white", cursor="hand2").pack(pady=10)

# Icon Label
icon_label = tk.Label(root, bg="#e0f7fa")
icon_label.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#e0f7fa", justify="left")
result_label.pack(pady=20)

root.mainloop()
