minutes = int(input("Enter the number of minutes worked: "))

working_days = minutes // (8 * 60)

remaining_minutes = minutes % (8 * 60)

hours = remaining_minutes // 60

remaining_minutes = remaining_minutes % 60

print(f"{working_days}:{hours}:{remaining_minutes}")