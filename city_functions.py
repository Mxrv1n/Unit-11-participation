def get_formatted_city(city, country,population):
    """Return a string like 'Santiago, Chile'."""
    return f"{city.title()}, {country.title()} - population {population}"