import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
import requests

API_KEY = "97f5b527794de797379fb734329cacfc"  # 🔹 Paste your OpenWeatherMap API key here

def center_window(window, width, height, parent=None):
    """Centers a window on screen or relative to parent"""
    window.update_idletasks()
    if parent:
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (width // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (height // 2)
    else:
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")

def start_weather_forecast():
    city = entry.get().strip()
    if not city:
        messagebox.showerror("Missing Input", "Please enter a city name.", parent=root)
        return

    def process():
        steps = [
            "🔎 Searching Location...",
            "☁️ Analyzing Cloud Patterns...",
            "💨 Measuring Wind Speed...",
            "🛰️ Gathering Satellite Data...",
            "🌡️ Checking Temperature Trends...",
            "📊 Finalizing Forecast..."
        ]

        progress_win = tk.Toplevel(root)
        progress_win.title("AI Weather Forecasting")
        center_window(progress_win, 400, 130, parent=root)
        progress_win.transient(root)
        progress_win.grab_set()

        progress_label = tk.Label(progress_win, text="Initializing...", font=("Arial", 11))
        progress_label.pack(pady=10)

        progress = ttk.Progressbar(progress_win, orient=tk.HORIZONTAL, length=350, mode='determinate')
        progress.pack(pady=10)

        total_steps = len(steps)

        try:
            for i in range(100):
                time.sleep(0.04)
                progress["value"] = i + 1
                step_index = (i * total_steps) // 100
                if step_index < total_steps:
                    progress_label.config(text=steps[step_index])
                progress_win.update()
        finally:
            progress_win.destroy()

        # 🔹 Fetch weather data from OpenWeatherMap
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()

            if data["cod"] == 200:
                weather = data["weather"][0]["description"].capitalize()
                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                wind = data["wind"]["speed"]

                report = (f"City: {city}\n"
                          f"Weather: {weather}\n"
                          f"Temperature: {temp}°C\n"
                          f"Humidity: {humidity}%\n"
                          f"Wind Speed: {wind} m/s")

                root.after(100, lambda: messagebox.showinfo("Forecast Ready", report, parent=root))
            else:
                root.after(100, lambda: messagebox.showerror("Error", "City not found", parent=root))

        except Exception as e:
            root.after(100, lambda: messagebox.showerror("Error", str(e), parent=root))

    threading.Thread(target=process, daemon=True).start()

# GUI setup
root = tk.Tk()
root.title("AI Weather Forecasting")
root.geometry("400x200")

heading = tk.Label(root, text="Enter your city name:", font=("Arial", 14))
heading.pack(pady=20)

entry = tk.Entry(root, font=("Arial", 12), justify="center")
entry.pack(pady=5)

forecast_button = tk.Button(root, text="Get Forecast", font=("Arial", 12), command=start_weather_forecast)
forecast_button.pack(pady=20)

root.mainloop()
