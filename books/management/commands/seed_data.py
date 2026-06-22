from django.core.management.base import BaseCommand
from books.models import Category, Book
from django.utils import timezone
from datetime import timedelta
import random


class Command(BaseCommand):
    help = 'Seed database with sample categories and books'

    def handle(self, *args, **options):
        categories_data = [
            {'name': 'Fiction', 'slug': 'fiction'},
            {'name': 'Non-Fiction', 'slug': 'non-fiction'},
            {'name': 'Education', 'slug': 'education'},
            {'name': 'Technology', 'slug': 'technology'},
            {'name': 'Business', 'slug': 'business'},
            {'name': 'Children', 'slug': 'children'},
            {'name': 'Manga', 'slug': 'manga'},
            {'name': 'E-Book', 'slug': 'e-book'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name']}
            )
            categories[cat.slug] = cat
            if created:
                self.stdout.write(f'Created category: {cat.name}')

        books_data = [
            {'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald', 'slug': 'the-great-gatsby', 'category': 'fiction', 'price': 12.99, 'description': 'A story of the mysteriously wealthy Jay Gatsby and his love for the beautiful Daisy Buchanan.', 'is_best_seller': True, 'rating': 4.5, 'pages': 180, 'stock': 15},
            {'title': 'To Kill a Mockingbird', 'author': 'Harper Lee', 'slug': 'to-kill-a-mockingbird', 'category': 'fiction', 'price': 14.99, 'description': 'The unforgettable novel of a childhood in a sleepy Southern town and the crisis of conscience that rocked it.', 'is_best_seller': True, 'is_new_arrival': True, 'rating': 4.8, 'pages': 281, 'stock': 20},
            {'title': '1984', 'author': 'George Orwell', 'slug': '1984', 'category': 'fiction', 'price': 11.99, 'description': 'A dystopian social science fiction novel and cautionary tale about the future of totalitarianism.', 'is_best_seller': True, 'rating': 4.6, 'pages': 328, 'stock': 12},
            {'title': 'The Alchemist', 'author': 'Paulo Coelho', 'slug': 'the-alchemist', 'category': 'fiction', 'price': 13.99, 'description': 'A magical story about following your dreams and listening to your heart.', 'is_best_seller': True, 'rating': 4.4, 'pages': 208, 'stock': 25},
            {'title': 'Clean Code', 'author': 'Robert C. Martin', 'slug': 'clean-code', 'category': 'technology', 'price': 39.99, 'description': 'A handbook of agile software craftsmanship that teaches you how to write better code.', 'is_best_seller': True, 'rating': 4.7, 'pages': 464, 'stock': 10},
            {'title': 'The Pragmatic Programmer', 'author': 'Andrew Hunt', 'slug': 'pragmatic-programmer', 'category': 'technology', 'price': 44.99, 'description': 'A guide to becoming a better programmer through practical advice and real-world examples.', 'is_new_arrival': True, 'rating': 4.6, 'pages': 352, 'stock': 8},
            {'title': 'Python Crash Course', 'author': 'Eric Matthes', 'slug': 'python-crash-course', 'category': 'education', 'price': 29.99, 'description': 'A fast-paced, no-nonsense guide to programming in Python.', 'is_new_arrival': True, 'rating': 4.5, 'pages': 544, 'stock': 18},
            {'title': 'Sapiens', 'author': 'Yuval Noah Harari', 'slug': 'sapiens', 'category': 'non-fiction', 'price': 18.99, 'description': 'A brief history of humankind that explores how biology and history have defined us.', 'is_best_seller': True, 'rating': 4.7, 'pages': 464, 'stock': 22},
            {'title': 'Atomic Habits', 'author': 'James Clear', 'slug': 'atomic-habits', 'category': 'non-fiction', 'price': 16.99, 'description': 'An easy and proven way to build good habits and break bad ones.', 'is_best_seller': True, 'is_new_arrival': True, 'rating': 4.8, 'pages': 320, 'stock': 30},
            {'title': 'The Lean Startup', 'author': 'Eric Ries', 'slug': 'the-lean-startup', 'category': 'business', 'price': 24.99, 'description': 'How today entrepreneurs use continuous innovation to create radically successful businesses.', 'rating': 4.3, 'pages': 336, 'stock': 14},
            {'title': 'Good to Great', 'author': 'Jim Collins', 'slug': 'good-to-great', 'category': 'business', 'price': 22.99, 'description': 'Why some companies make the leap and others don\'t.', 'is_new_arrival': True, 'rating': 4.4, 'pages': 320, 'stock': 11},
            {'title': 'Naruto Vol. 1', 'author': 'Masashi Kishimoto', 'slug': 'naruto-vol-1', 'category': 'manga', 'price': 9.99, 'description': 'The story of Naruto Uzumaki, a young ninja who seeks recognition and dreams of becoming the Hokage.', 'is_audiobook': True, 'rating': 4.5, 'pages': 192, 'stock': 35},
            {'title': 'One Piece Vol. 1', 'author': 'Eiichiro Oda', 'slug': 'one-piece-vol-1', 'category': 'manga', 'price': 9.99, 'description': 'Follow Monkey D. Luffy and his pirate crew in search of the greatest treasure, the One Piece.', 'is_audiobook': True, 'rating': 4.7, 'pages': 208, 'stock': 28},
            {'title': 'Attack on Titan Vol. 1', 'author': 'Hajime Isayama', 'slug': 'attack-on-titan-vol-1', 'category': 'manga', 'price': 10.99, 'description': 'In a world where humanity lives behind walls, giant Titans threaten their existence.', 'is_audiobook': True, 'is_new_arrival': True, 'rating': 4.6, 'pages': 192, 'stock': 20},
            {'title': 'Charlotte\'s Web', 'author': 'E.B. White', 'slug': 'charlottes-web', 'category': 'children', 'price': 8.99, 'description': 'The story of a pig named Wilbur and his friendship with a spider named Charlotte.', 'is_best_seller': True, 'rating': 4.6, 'pages': 192, 'stock': 40},
            {'title': 'The Very Hungry Caterpillar', 'author': 'Eric Carle', 'slug': 'very-hungry-caterpillar', 'category': 'children', 'price': 6.99, 'description': 'A classic story of a caterpillar who eats his way through a variety of foods.', 'rating': 4.5, 'pages': 26, 'stock': 50},
            {'title': 'A Brief History of Time', 'author': 'Stephen Hawking', 'slug': 'brief-history-of-time', 'category': 'education', 'price': 15.99, 'description': 'A landmark volume in science writing by one of the great minds of our time.', 'is_new_arrival': True, 'rating': 4.4, 'pages': 256, 'stock': 16},
            {'title': 'The Catcher in the Rye', 'author': 'J.D. Salinger', 'slug': 'catcher-in-the-rye', 'category': 'fiction', 'price': 12.99, 'description': 'The story of Holden Caulfield and his teenage angst in New York City.', 'is_best_seller': True, 'rating': 4.0, 'pages': 234, 'stock': 19},
        ]

        for bk in books_data:
            cat_slug = bk.pop('category')
            book, created = Book.objects.get_or_create(
                slug=bk['slug'],
                defaults={
                    **bk,
                    'category': categories[cat_slug],
                    'published_date': timezone.now().date() - timedelta(days=random.randint(1, 365)),
                }
            )
            if created:
                self.stdout.write(f'Created book: {book.title}')

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {Category.objects.count()} categories and {Book.objects.count()} books'))
