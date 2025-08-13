from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import FileExtensionValidator

User = get_user_model()


class Video(models.Model):
    '''Модель видео'''

    QUALITY_CHOICES = [
        ('HD', 'HD (720p)'),
        ('FHD', 'FHD (1080p)'),
        ('UHD', 'UHD (4K)'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='videos')
    name = models.CharField(max_length=255)
    is_published = models.BooleanField(default=False)
    total_likes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'videos_video'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} by {self.owner.username}'


class VideoFile(models.Model):
    '''Модель файла видео'''

    QUALITY_CHOICES = [
        ('HD', 'HD (720p)'),
        ('FHD', 'FHD (1080p)'),
        ('UHD', 'UHD (4K)'),
    ]

    video = models.ForeignKey(
        Video, on_delete=models.CASCADE, related_name='video_files'
    )
    file = models.FileField(
        upload_to='videos/',
        validators=[FileExtensionValidator(allowed_extensions=['mp4', 'avi', 'mov'])],
    )
    quality = models.CharField(max_length=3, choices=QUALITY_CHOICES, default='HD')

    class Meta:
        db_table = 'videos_videofile'
        unique_together = ['video', 'quality']

    def __str__(self):
        return f'{self.video.name} - {self.quality}'


class Like(models.Model):
    '''Модель лайка'''

    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'videos_like'
        unique_together = ['video', 'user']
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} likes {self.video.name}'
