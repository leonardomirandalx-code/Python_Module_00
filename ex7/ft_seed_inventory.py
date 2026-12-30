def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit != "packets" and unit != "grams" and unit != "area":
        print("Unknown unit type")
    elif unit == "grams":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} total")
    elif unit == "packets":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} available")
    else:
        print(
            f"{seed_type.capitalize()} seeds: covers {quantity} square meters")
