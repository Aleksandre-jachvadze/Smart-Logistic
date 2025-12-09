def weather_eta_multiplier(weather="clear"):
    if weather == "rain":
        return 1.2
    elif weather == "snow":
        return 1.5
    return 1.0
