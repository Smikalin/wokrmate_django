from django.contrib.auth.models import AbstractUser


class AppUser(AbstractUser):
    '''Модель пользователя'''

    class Meta:
        db_table = 'users_appuser'
