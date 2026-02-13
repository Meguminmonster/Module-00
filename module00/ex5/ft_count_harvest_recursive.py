def ft_count_harvest_recursive():
    harvest = int(input("Days until harvest: "))

    def count(current_day):
        if current_day > harvest:
            return
        print(f"Day {current_day}")
        count(current_day + 1)
    count(1)
    print("Harvest time!")
