"""
Seed data command - populates the database with initial data for testing.
Usage: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from apps.history.models import HistoricalEvent
from apps.focus.models import FocusItem, FocusCheck
from apps.lists.models import List, ListItem
from apps.movies.models import Movie
from apps.sports.models import SportsLink
from apps.ideas.models import Idea


class Command(BaseCommand):
    help = 'Seed the database with initial data for LifeHub'

    def handle(self, *args, **options):
        self.stdout.write('Seeding LifeHub data...')

        # --- Historical Events ---
        events_data = [
            (1969, 'July 20', 'Apollo 11 lands on the Moon — first human footsteps on lunar surface.'),
            (1989, 'November 9', 'Berlin Wall falls, marking the end of the Cold War divide.'),
            (2007, 'June 29', 'First iPhone released — revolutionizes mobile computing forever.'),
            (2020, 'December 14', 'First COVID-19 vaccine administered in the United States.'),
            (1776, 'July 4', 'Declaration of Independence adopted by the Continental Congress.'),
        ]
        for year, date, event in events_data:
            HistoricalEvent.objects.get_or_create(
                year=year, date=date, event=event,
                defaults={'source': 'manual'}
            )
        self.stdout.write(f'  Created {HistoricalEvent.objects.count()} historical events')

        # --- Focus Items ---
        focus_data = ['Exercise 30 minutes daily', 'Read for 20 minutes', 'Meditate 10 minutes']
        for title in focus_data:
            item, created = FocusItem.objects.get_or_create(title=title, status='pending')
            if created:
                # Check in some days to show progress
                import random
                for day in range(1, 22):
                    is_checked = random.random() < 0.3  # ~30% chance checked
                    FocusCheck.objects.create(
                        focus_item=item,
                        day_number=day,
                        is_checked=is_checked,
                        checked_at=timezone.now() if is_checked else None
                    )
        self.stdout.write(f'  Created {FocusItem.objects.count()} focus items')

        # --- Lists ---
        grocery, _ = List.objects.get_or_create(title='Grocery List')
        for content in ['Milk', 'Eggs', 'Tomatoes', 'Bread', 'Avocados']:
            ListItem.objects.get_or_create(list=grocery, content=content)

        tasks, _ = List.objects.get_or_create(title='Weekend Tasks')
        for content in ['Clean garage', 'Water plants', 'Meal prep', 'Call mom']:
            ListItem.objects.get_or_create(list=tasks, content=content)

        self.stdout.write(f'  Created {List.objects.count()} lists')

        # --- Movies ---
        movies_data = [
            {'title': 'The Grand Budapest Hotel', 'note': 'Wes Anderson masterpiece'},
            {'title': 'Interstellar', 'note': 'Need to rewatch in IMAX'},
            {'title': 'Spirited Away', 'note': 'Studio Ghibli classic'},
        ]
        for m in movies_data:
            Movie.objects.get_or_create(title=m['title'], defaults={'note': m['note']})
        self.stdout.write(f'  Created {Movie.objects.count()} movies')

        # --- Sports Links ---
        links_data = [
            ('NBA Scores', 'https://www.espn.com/nba/scoreboard'),
            ('Premier League', 'https://www.premierleague.com'),
            ('F1 Live Timing', 'https://www.formula1.com'),
        ]
        for title, url in links_data:
            SportsLink.objects.get_or_create(title=title, url=url)
        self.stdout.write(f'  Created {SportsLink.objects.count()} sports links')

        # --- Ideas ---
        ideas_data = [
            'Start a weekly newsletter about design and technology',
            'Build a habit tracking app with friends',
            'Learn to play the piano — start with 15 min/day',
            'Create a personal knowledge base with Obsidian',
        ]
        for content in ideas_data:
            Idea.objects.get_or_create(content=content)
        self.stdout.write(f'  Created {Idea.objects.count()} ideas')

        self.stdout.write(self.style.SUCCESS('✓ LifeHub seeded successfully!'))
