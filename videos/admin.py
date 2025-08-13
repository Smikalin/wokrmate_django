from django.contrib import admin
from .models import Video, VideoFile, Like


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    '''Админка для модели Video'''

    list_display = ('name', 'owner', 'is_published', 'total_likes', 'created_at')
    list_filter = ('is_published', 'created_at', 'owner')
    search_fields = ('name', 'owner__username')
    readonly_fields = ('total_likes', 'created_at')
    ordering = ('-created_at',)

    fieldsets = (
        ('Основная информация', {'fields': ('name', 'owner', 'is_published')}),
        (
            'Статистика',
            {'fields': ('total_likes', 'created_at'), 'classes': ('collapse',)},
        ),
    )


@admin.register(VideoFile)
class VideoFileAdmin(admin.ModelAdmin):
    '''Админка для модели VideoFile'''

    list_display = ('video', 'quality', 'file')
    list_filter = ('quality', 'video__owner')
    search_fields = ('video__name', 'video__owner__username')
    ordering = ('video__name', 'quality')


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    '''Админка для модели Like'''

    list_display = ('user', 'video', 'created_at')
    list_filter = ('created_at', 'video__owner')
    search_fields = ('user__username', 'video__name')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
