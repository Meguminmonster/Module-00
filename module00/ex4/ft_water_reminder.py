def ft_water_reminder():
    days = int(input("Days since last watering: "))
    reminder = 2
    if days > reminder:
        print("Water the plants!")
    else:
        print("Plants are fine")
