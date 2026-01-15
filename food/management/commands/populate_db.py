from django.core.management.base import BaseCommand
from food.models import Category, Product
import random

class Command(BaseCommand):
    help = 'Populate database with sample data in Uzbek'

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()
        Product.objects.all().delete()
        
        categories = ['Burgerlar', 'Pitsa', 'Ichimliklar', 'Shirinliklar', 'Salatlar', 'Tovuq']
        
        for cat_name in categories:
            category = Category.objects.create(name=cat_name)
            self.stdout.write(f'Kategoriya yaratildi: {cat_name}')
            
            for i in range(1, 6):
                Product.objects.create(
                    category=category,
                    name=f'{cat_name} {i}',
                    description=f'Mazali {cat_name.lower()} {i}, maxsus masalliqlar va ajoyib ta\'mga ega.',
                    price=random.choice([5.99, 8.99, 12.99, 15.50, 20.00]),
                )
                self.stdout.write(f'  Mahsulot yaratildi: {cat_name} {i}')
        
        self.stdout.write(self.style.SUCCESS('Ma\'lumotlar bazasi muvaffaqiyatli to\'ldirildi'))
