import random
from random import randint

from faker import Faker

faker = Faker()
ru_faker = Faker("ru_RU")

class DataGenerator:

    @staticmethod
    def generate_random_password():
        return faker.password(length=10, special_chars=True, digits=True, upper_case=True, lower_case=True)

    @staticmethod
    def generate_random_email():
        return faker.email(domain="mail.ru")

    @staticmethod
    def generate_random_name():
        return f"{faker.first_name()} {faker.last_name()}"

    @staticmethod
    def generate_random_movie():
        return ru_faker.sentence(nb_words=3).rstrip(".")

    @staticmethod
    def generate_random_description():
        return f"{ru_faker.sentence(nb_words=10)} {ru_faker.sentence(nb_words=8)}"

    @staticmethod
    def generate_random_genreId():
        return faker.random_int(min=1, max=10)

    @staticmethod
    def generate_random_price():
        return faker.random_int(min=1, max=1000)

    @staticmethod
    def generate_random_imageUrl():
        return faker.image_url()

    @staticmethod
    def generate_random_boolean():
        return faker.boolean()

    @staticmethod
    def generate_random_location():
        return random.choice(["MSK", "SPB"])

data = DataGenerator()
print(data.generate_random_location())