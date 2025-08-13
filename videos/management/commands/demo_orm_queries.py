from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import connection, reset_queries, transaction
from videos.models import Video

User = get_user_model()


class Command(BaseCommand):
    help = 'Демонстрация различных ORM запросов и их SQL вывода'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS(
            '=== Демонстрация различных ORM запросов и их SQL вывода ===\n'
        ))

        reset_queries()

        # 1. all()
        self.stdout.write('1. all() query:')
        videos = Video.objects.all()[:5]
        list(videos)
        self._print_last_query()

        # 2. filter()
        self.stdout.write('\n2. filter() query:')
        published_videos = Video.objects.filter(is_published=True)[:5]
        list(published_videos)
        self._print_last_query()

        # 3. exclude()
        self.stdout.write('\n3. exclude() query:')
        non_published_videos = Video.objects.exclude(is_published=True)[:5]
        list(non_published_videos)
        self._print_last_query()

        # 4. save()
        self.stdout.write('\n4. save() query:')
        if Video.objects.exists():
            video = Video.objects.first()
            video.name = f'{video.name} (updated)'
            video.save()
            self._print_last_query()

        # 5. defer()
        self.stdout.write('\n5. defer() query:')
        videos_deferred = Video.objects.defer('total_likes')[:5]
        list(videos_deferred)
        self._print_last_query()

        # 6. only()
        self.stdout.write('\n6. only() query:')
        videos_only = Video.objects.only('name', 'owner')[:5]
        list(videos_only)
        self._print_last_query()

        # 7. values()
        self.stdout.write('\n7. values() query:')
        video_values = Video.objects.values('name', 'total_likes')[:5]
        list(video_values)
        self._print_last_query()

        # 8. values_list()
        self.stdout.write('\n8. values_list() query:')
        video_ids = Video.objects.values_list('id', flat=True)[:5]
        list(video_ids)
        self._print_last_query()

        # 9. select_related()
        self.stdout.write('\n9. select_related() query:')
        videos_with_owner = Video.objects.select_related('owner')[:5]
        list(videos_with_owner)
        self._print_last_query()

        # 10. prefetch_related()
        self.stdout.write('\n10. prefetch_related() query:')
        videos_with_files = Video.objects.prefetch_related('video_files')[:5]
        list(videos_with_files)
        self._print_last_query()

        # 11. select_for_update()
        self.stdout.write('\n11. select_for_update() query:')
        if Video.objects.exists():

            with transaction.atomic():
                video = Video.objects.select_for_update().first()
                self._print_last_query()

        # 12. get_or_create()
        self.stdout.write('\n12. get_or_create() query:')
        if User.objects.exists():
            user = User.objects.first()
            video, created = Video.objects.get_or_create(
                name='Demo Video for ORM',
                owner=user,
                defaults={'is_published': True},
            )
            self._print_last_query()

        # 13. count()
        self.stdout.write('\n13. count() query:')
        Video.objects.count()
        self._print_last_query()

        # 14. exists()
        self.stdout.write('\n14. exists() query:')
        Video.objects.exists()
        self._print_last_query()

        self.stdout.write(
            self.style.SUCCESS('\n=== Демонстрация завершена ===')
        )

    def _print_last_query(self):
        '''Вывод последнего выполненного SQL запроса'''
        if connection.queries:
            last_query = connection.queries[-1]
            self.stdout.write(f'SQL: {last_query["sql"]}')
            self.stdout.write(f'Time: {last_query["time"]}s\n')
