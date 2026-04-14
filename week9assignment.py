def aqi_report(raw_data, threshold_str, delimiter):
    clean_data = " ".join(raw_data.strip().split())
    parts = []
    for item in clean_data.split("|"):
        parts.append(item.strip())
    district_name = parts[0]
    raw_readings = parts[1:]
    readings = []
    for r in raw_readings:
        readings.append(float(r))
    count = len(readings)
    sorted_readings = list(readings) 
    sorted_readings.sort()
    best = sorted_readings[0]
    worst = sorted_readings[-1]
    threshold = float(threshold_str)
    unhealthy_count = 0
    for val in readings:
        if val > threshold:
            unhealthy_count += 1
    str_readings = []
    for val in readings:
        str_readings.append(str(val))
    aqi_line = delimiter.join(str_readings)    
    result = f"District: {district_name}\n"
    result += f"Count: {count}\n"
    result += f"Best: {best}\n"
    result += f"Worst: {worst}\n"
    result += f"Over {threshold}: {unhealthy_count}\n"
    result += f"AQI: {aqi_line}"
    return result
print(aqi_report("  Chilanzar District  |  78.0  |  92.5  |  65.3  |  110.8  |  88.4  ","90.0", " | "))
print("-" * 30)
print(aqi_report("  Yunusabad  |  45.2  |  55.7  |  38.9  |  62.1  ","50.0", ", "))