import io
from pathlib import Path
import random
import math

def get_formatted_name(first, last):
    """Return a full name, neatly formatted."""
    full_name = f"{first} {last}"
    return full_name.title()

print(get_formatted_name('MARvIn', 'pErez'))