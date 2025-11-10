# app/generators/faker_generator.py

from faker import Faker

fake = Faker()

def generate_faker_data(prompt: str):
    """Generate mock test data using Faker library based on prompt keywords."""
    data = {}

    if "name" in prompt.lower():
        data["name"] = fake.name()
    if "email" in prompt.lower():
        data["email"] = fake.email()
    if "address" in prompt.lower():
        data["address"] = fake.address()
    if "company" in prompt.lower():
        data["company"] = fake.company()
    if "phone" in prompt.lower() or "mobile" in prompt.lower():
        data["phone_number"] = fake.phone_number()

    # If no specific keyword found, just give random text
    if not data:
        data["sample_text"] = fake.text()

    return data
