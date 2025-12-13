import tkinter as tk
from tkinter import ttk

# Main window
root = tk.Tk()
root.title("Weather Forecast")
root.geometry("400x600")  # Adjust based on your preference

# Top Bar
top_frame = tk.Frame(root, bg="black")
top_frame.pack(fill=tk.X)

# Title
title_label = tk.Label(top_frame, text="timeanddate", font=("Arial", 16, "bold"), bg="black", fg="white")
title_label.pack(side=tk.LEFT, padx=10)

# Search icon
search_icon = tk.Label(top_frame, text="🔍", bg="black", fg="white", font=("Arial", 16))
search_icon.pack(side=tk.RIGHT, padx=10)

# Content Frame
content_frame = tk.Frame(root, bg="#00796b")
content_frame.pack(fill=tk.BOTH, expand=True)

# Header
header_label = tk.Label(content_frame, text="Howrah 14 Day Extended Forecast", font=("Arial", 18, "bold"),
                            bg="#00796b", fg="white")
header_label.pack(pady=10)

# Search bar
search_frame = tk.Frame(content_frame, bg="#00796b")
search_frame.pack(pady=5)
search_entry = tk.Entry(search_frame, width=25, font=("Arial", 14))
search_entry.pack(side=tk.LEFT, padx=5)
search_button = tk.Button(search_frame, text="🔍", font=("Arial", 12), bg="white", relief="flat")
search_button.pack(side=tk.RIGHT)

# Tab bar
tab_frame = tk.Frame(content_frame, bg="#e0e0e0")
tab_frame.pack(fill=tk.X, pady=(10, 0))
tabs = ["Time", "Weather", "Time Zone", "DST", "Sun & Moon"]
for tab in tabs:
    tab_label = tk.Label(tab_frame, text=tab, font=("Arial", 10), bg="#e0e0e0", fg="black", padx=10)
    tab_label.pack(side=tk.LEFT)

# Sub-tab bar
subtab_frame = tk.Frame(content_frame, bg="white")
subtab_frame.pack(fill=tk.X)
subtabs = ["Today", "Hourly", "14 Days", "Past", "Climate"]
for i, subtab in enumerate(subtabs):
    fg_color = "blue" if subtab == "14 Days" else "black"
    subtab_label = tk.Label(subtab_frame, text=subtab, font=("Arial", 10), fg=fg_color, bg="white", padx=10)
    subtab_label.pack(side=tk.LEFT)

# Current weather info
weather_frame = tk.Frame(content_frame, bg="#e0f7fa", bd=1, relief="solid")
weather_frame.pack(fill=tk.X, pady=(10, 0), padx=10)
current_label = tk.Label(weather_frame, text="Currently:   28 °C. Haze.", font=("Arial", 12), bg="#e0f7fa", anchor="w")
current_label.pack(fill=tk.X, padx=10, pady=10)
station_label = tk.Label(weather_frame, text="(Weather station: Calcutta / Dum Dum, India).", font=("Arial", 10), bg="#e0f7fa")
station_label.pack(fill=tk.X, padx=10)
see_more_label = tk.Label(weather_frame, text="See more current weather ➔", font=("Arial", 10, "underline"), bg="#e0f7fa", fg="blue", anchor="w", cursor="hand2")
see_more_label.pack(fill=tk.X, padx=10, pady=(0, 10))

# Forecast title
forecast_title = tk.Label(content_frame, text="Howrah Extended Forecast with high and low temperatures", font=("Arial", 12, "bold"), bg="#00796b", fg="white", wraplength=350, justify="left")
forecast_title.pack(pady=10)

root.mainloop()
