from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from faker import Faker
import random

from videos.models import Video, VideoFile

User = get_user_model()
fake = Faker()


class Command(BaseCommand):
    help = 'Генерация тестовых данных: 10k пользователей и 100k опубликованных видео'

    def add_arguments(self, parser):
        parser.add_argument(
            '--users',
            type=int,
            default=10000,
            help='Количество пользователей для создания (по умолчанию: 10000)',
        )
        parser.add_argument(
            '--videos',
            type=int,
            default=100000,
            help='Количество видео для создания (по умолчанию: 100000)',
        )

    def handle(self, *args, **options):
        num_users = options["users"]
        num_videos = options["videos"]

        self.stdout.write(self.style.SUCCESS(f'Создание {num_users} пользователей...'))

        users = []
        for i in range(num_users):
            user = User.objects.create_user(
                username=fake.unique.user_name(),
                email=fake.unique.email(),
                password='testpass123',
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                is_staff=random.choice([True, False, False, False]),
            )
            users.append(user)

            if (i + 1) % 1000 == 0:
                self.stdout.write(f'Создано {i + 1} пользователей...')

        self.stdout.write(
            self.style.SUCCESS(f'Создано {len(users)} пользователей успешно!')
        )

        self.stdout.write(self.style.SUCCESS(f'Создание {num_videos} видео...'))

        videos_created = 0
        batch_size = 1000

        for i in range(0, num_videos, batch_size):
            batch_videos = []
            current_batch_size = min(batch_size, num_videos - i)

            for j in range(current_batch_size):
                owner = random.choice(users)
                video = Video(
                    owner=owner,
                    name=fake.sentence(nb_words=4),
                    is_published=True,
                    total_likes=random.randint(0, 1000),
                    created_at=fake.date_time_between(start_date='-1y', end_date='now'),
                )
                batch_videos.append(video)

            Video.objects.bulk_create(batch_videos)
            videos_created += len(batch_videos)

            self.stdout.write(f'Создано {videos_created} видео...')

        self.stdout.write(
            self.style.SUCCESS(f'Создано {videos_created} видео успешно!')
        )

        self.stdout.write(self.style.SUCCESS('Создание файлов видео...'))

        videos = Video.objects.all()
        video_files_created = 0

        for video in videos[:1000]:
            qualities = random.sample(['HD', 'FHD', 'UHD'], random.randint(1, 3))

            for quality in qualities:
                video_file = VideoFile(
                    video=video,
                    quality=quality,
                    file=f'videos/{video.id}_{quality}.mp4',
                )
                video_file.save()
                video_files_created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Создано {video_files_created} файлов видео успешно!'
            )
        )

        self.stdout.write(self.style.SUCCESS('Тестовая генерация данных завершена!'))
