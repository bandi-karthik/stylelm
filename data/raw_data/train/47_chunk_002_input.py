def jonny_daily_pay(high_temp: float, base_rate: float, hours_worked: float) -> float:
    """Calculate Jonny's pay after applying the temperature-based hourly rate increase."""
    if high_temp <= 70:
        return hours_worked * base_rate

    temperature_steps = int((high_temp - 70) // 10)
    rate_multiplier = 1 + (temperature_steps * 0.10)
    adjusted_rate = base_rate * rate_multiplier
    return hours_worked * adjusted_rate


# Example checks
# print(jonny_daily_pay(90, 50, 2))
# print(jonny_daily_pay(83.21, 18.44, 11.79))
# print(jonny_daily_pay(50, 40, 8))
