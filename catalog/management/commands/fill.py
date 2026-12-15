import json

from django.core.management import BaseCommand

from catalog.models import Product, Category


class Command(BaseCommand):

    @staticmethod
    def json_read_categories():
    # Здесь мы получаем данные из фикстурв с категориями
        with open("first_fixture_data.json", encoding="utf-8") as file:
            data = json.load(file)
        return [item for item in data if item["model"] == "catalog.category"]

    @staticmethod
    def json_read_products():
    # Здесь мы получаем данные из фикстурв с продуктами
        with open("first_fixture_data.json", encoding="utf-8") as file:
            data = json.load(file)
        return [item for item in data if item["model"] == "catalog.product"]

    def handle(self, *args, **options):
        # Удалите все продукты
        # Удалите все категории
        Product.objects.all().delete()
        Category.objects.all().delete()

        # Создайте списки для хранения объектов
        product_for_create = []
        category_for_create = []

        # Обходим все значения категорий из фиктсуры для получения информации об одном объекте
        for category in self.json_read_categories():
            category_for_create.append(
                Category(
                id=category["pk"],
                name=category["fields"]["name"],
                description=category["fields"]["description"],
            )
        )

        # Создаем объекты в базе с помощью метода bulk_create()
        Category.objects.bulk_create(category_for_create)

        # Обходим все значения продуктов из фиктсуры для получения информации об одном объекте
        for product in self.json_read_products():
            product_for_create.append(
                Product(
                id=product["pk"],
                name=product["fields"]["name"],
                description=product["fields"]["description"],
                image=product["fields"]["image"],
                category=Category.objects.get(
                    pk=product["fields"]["category"]
                ),
                price=product["fields"]["price"],
                create_at=product["fields"]["create_at"],
                updated_at=product["fields"]["updated_at"],
            )
        )

        # Создаем объекты в базе с помощью метода bulk_create()
        Product.objects.bulk_create(product_for_create)
