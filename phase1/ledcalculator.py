lamp_w=float(input("Enter lamp power in watts: "))
hours_per_day=float(input("Enter hours used per day: "))
price_per_kwh=float(input("Enter price per kWh: "))
daily_kwh=lamp_w*hours_per_day/1000
monthly_kwh=daily_kwh*30
monthly_cost=monthly_kwh*price_per_kwh
print("daily energy consumption: ", daily_kwh, " kWh")
print("monthly energy consumption: ", monthly_kwh, " kWh")
print("monthly cost: ETB", monthly_cost)