import random
# Function to simulate sensor data
def get_sensor_data():
    return {
        "temperature": random.uniform(25, 40),
        "humidity": random.uniform(15, 60),
        "light": random.uniform(100, 1200),
        "soil_moisture": random.uniform(20, 80),
        "co2": random.uniform(800, 1500)
    }

# Watering logic
def control_watering(temp, humidity, soil_moisture):
    if soil_moisture < 35 and (humidity < 40 or temp > 30):
        return "Initiate watering"
    elif 35 <= soil_moisture <= 50 and temp > 35:
        return "Light watering"
    elif soil_moisture > 70:
        return "Skip watering"
    else:
        return "No watering needed"

# Shading logic  
def control_shading(light):
    match light:
        case _ if light < 300:
            return "Open shades"
        case _ if 300 <= light <= 800:
            return "No action"
        case _ if 800 < light <= 1000:
            return "Close shades partially"
        case _ if light > 1000:
            return "Close shades fully"

# Alert system logic
def generate_alerts(temp, humidity, co2, soil_moisture, light):
    conditions = [
        temp > 36,
        humidity < 25,
        co2 > 1200,
        soil_moisture < 30,
        light > 1100
    ]
    return conditions.count(True) >= 3

# Moving average 
def moving_average(data, window_size=3):
    if len(data) < window_size:
        return sum(data) / len(data)
    else:
        return sum(data[-window_size:]) / window_size

# Main simulation loop
def run_simulation(intervals=10):
    consecutive_alerts = 0
    soil_trend = []

    print("=== START SIMULATION ===\n")
    for i in range(1, intervals + 1):
        print(f"--- Interval {i} ---")
        data = get_sensor_data()
        temp = data['temperature']
        humidity = data['humidity']
        light = data['light']
        soil = data['soil_moisture']
        co2 = data['co2']

        # Store soil moisture for moving average
        soil_trend.append(soil)

        # Decisions
        watering = control_watering(temp, humidity, soil)
        shading = control_shading(light)
        alert = generate_alerts(temp, humidity, co2, soil, light)

        if alert:
            consecutive_alerts += 1
            alert_status = "RISK ALERT"
        else:
            consecutive_alerts = 0
            alert_status = "Normal"

        critical_flag = "YES" if consecutive_alerts > 2 else "NO"

        # Moving average recommendation
        avg_soil = moving_average(soil_trend)
        if avg_soil < 35:
            recommend = "watering needed next interval"
        else:
            recommend = "No watering needed next interval"

        # Output
        print(f"Temp: {temp:.1f}°C, Humidity: {humidity:.1f}%, Light: {light:.1f} lux")
        print(f"Soil Moisture: {soil:.1f}%, CO2: {co2:.1f} ppm")
        print(f"Watering Decision: {watering}")
        print(f"Shading Decision: {shading}")
        print(f"Alert Status: {alert_status}")
        print(f"Critical Risk Flag: {critical_flag}")
        print(f"Recommendation: {recommend}\n")

    print("=== SIMULATION COMPLETE ===")

run_simulation()
