def ft_plant_age():
    days = int(input("Enter plant age in days: "))
    harvest = 60
    if (days > harvest):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow")
