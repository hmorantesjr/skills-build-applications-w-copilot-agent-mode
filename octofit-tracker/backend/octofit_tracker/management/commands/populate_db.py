from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from djongo import models

from octofit_tracker import models as app_models

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Populating octofit_db with test data...'))
        with transaction.atomic():
            # Clear existing data
            app_models.Team.objects.all().delete()
            app_models.Activity.objects.all().delete()
            app_models.Leaderboard.objects.all().delete()
            app_models.Workout.objects.all().delete()
            get_user_model().objects.all().delete()

            # Create Teams
            marvel = app_models.Team.objects.create(name='Marvel')
            dc = app_models.Team.objects.create(name='DC')

            # Create Users
            User = get_user_model()
            tony = User.objects.create_user(username='tony', email='tony@stark.com', password='ironman', team=marvel)
            steve = User.objects.create_user(username='steve', email='steve@rogers.com', password='cap', team=marvel)
            bruce = User.objects.create_user(username='bruce', email='bruce@wayne.com', password='batman', team=dc)
            clark = User.objects.create_user(username='clark', email='clark@kent.com', password='superman', team=dc)

            # Create Activities
            app_models.Activity.objects.create(user=tony, type='run', duration=30, calories=300)
            app_models.Activity.objects.create(user=steve, type='cycle', duration=45, calories=400)
            app_models.Activity.objects.create(user=bruce, type='swim', duration=60, calories=500)
            app_models.Activity.objects.create(user=clark, type='run', duration=50, calories=450)

            # Create Workouts
            app_models.Workout.objects.create(name='Morning Cardio', description='Cardio for all heroes', suggested_for='all')
            app_models.Workout.objects.create(name='Strength Training', description='Strength for DC', suggested_for='dc')
            app_models.Workout.objects.create(name='Agility Drills', description='Agility for Marvel', suggested_for='marvel')

            # Create Leaderboard
            app_models.Leaderboard.objects.create(team=marvel, points=700)
            app_models.Leaderboard.objects.create(team=dc, points=950)

        self.stdout.write(self.style.SUCCESS('octofit_db successfully populated!'))
