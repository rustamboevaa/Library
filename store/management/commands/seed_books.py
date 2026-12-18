from django.core.management.base import BaseCommand
from store.models import Category, Book

class Command(BaseCommand):
    help = "Do'kon uchun namunaviy kategoriyalar va kitoblar yaratadi"

    def handle(self, *args, **options):
        samples = {
            "Badiiy adabiyot": [
                ("O'tkan kunlar", "Abdulla Qodiriy", 35000, "O'zbek adabiyotining mashhur romani."),
                ("Mehrobdan chayon", "Abdulla Qodiriy", 32000, "Tarixiy va ijtimoiy roman."),
            ],
            "Shaxsiy rivojlanish": [
                ("Atom odatlar", "James Clear", 55000, "Yaxshi odatlarni shakllantirish haqida."),
                ("Muvaffaqiyat sari", "Muallif", 40000, "Maqsad va intizom haqida kitob."),
            ],
            "Bolalar kitoblari": [
                ("Ertaklar olami", "Xalq og'zaki ijodi", 25000, "Bolalar uchun ertaklar to'plami."),
            ],
        }
        for category_name, books in samples.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for title, author, price, description in books:
                Book.objects.get_or_create(title=title, defaults={
                    "author": author, "price": price, "description": description,
                    "category": category, "stock": 20,
                })
        self.stdout.write(self.style.SUCCESS("Namunaviy kitoblar qo'shildi."))
