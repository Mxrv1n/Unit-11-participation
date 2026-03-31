'''11-1 city country'''
from city_functions import get_formatted_city

def test_city_country():
    formatted_city = get_formatted_city('santiago', 'chile')
    assert formatted_city == 'Santiago, Chile'
def test_city_country_population():
    formatted_city = get_formatted_city('santiago', 'chile', population=5000000)
    assert formatted_city == 'Santiago, Chile - population 5000000'

print(get_formatted_city('santiago', 'chile'))
print(get_formatted_city('santiago', 'chile', population=5000000))