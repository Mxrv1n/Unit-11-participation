'''11-1 city country'''
from city_functions import get_formatted_city

def test_city_country():
    formatted_city = get_formatted_city('santiago', 'chile')
    assert formatted_city == 'Santiago, Chile'

print(get_formatted_city('santiago', 'chile'))