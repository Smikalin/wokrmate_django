from rest_framework import serializers
from .models import Video, VideoFile, Like

class VideoFileSerializer(serializers.ModelSerializer):
    '''Сериализатор для модели VideoFile'''

    class Meta:
        model = VideoFile
        fields = ['id', 'file', 'quality']


class VideoSerializer(serializers.ModelSerializer):
    '''Сериализатор для модели Video с вложенными файлами видео'''

    owner_username = serializers.CharField(source='owner.username', read_only=True)
    video_files = VideoFileSerializer(many=True, read_only=True)

    class Meta:
        model = Video
        fields = [
            'id',
            'owner_username',
            'name',
            'total_likes',
            'created_at',
            'video_files',
        ]
        read_only_fields = ['total_likes']


class VideoDetailSerializer(VideoSerializer):
    '''Детальный сериализатор для модели Video'''

    class Meta(VideoSerializer.Meta):
        fields = VideoSerializer.Meta.fields + ['is_published']


class LikeSerializer(serializers.ModelSerializer):
    '''Сериализатор для модели Like'''

    class Meta:
        model = Like
        fields = ['id', 'video', 'user', 'created_at']
        read_only_fields = ['user', 'created_at']


class VideoStatisticsSerializer(serializers.Serializer):
    '''Сериализатор для статистики видео'''

    username = serializers.CharField()
    likes_sum = serializers.IntegerField()
