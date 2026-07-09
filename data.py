import random

VALID_PASSWORD = "123456" 
INVALID_PASSWORD = "12345"

def generate_unique_email(domain = "yandex.ru"):

    first_name = "sofia"
    last_name = "yakovchenko"
    cohort_number = "49"
    random_digits = f"{random.randint(0, 999):03d}"  
    return f"{first_name}{last_name}{cohort_number}{random_digits}@{domain}"

