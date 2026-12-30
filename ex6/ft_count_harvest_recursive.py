def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))

    def ft_counter(days: int) -> None:
        if days > 0:
            ft_counter(days - 1)
            print(f"Day {days}")

    ft_counter(days)
    print("Harvest time!")
