from faker import Faker

faker = Faker()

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