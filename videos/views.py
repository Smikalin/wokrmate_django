from django.db import transaction
from django.db.models import Sum, Q, Subquery, OuterRef
from django.contrib.auth import get_user_model
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from .models import Video, Like
from .serializers import (
    VideoSerializer,
    VideoDetailSerializer,
    LikeSerializer,
    VideoStatisticsSerializer,
)
from .permissions import VideoAccessPermission, StaffOnlyPermission

User = get_user_model()


class VideoViewSet(viewsets.ReadOnlyModelViewSet):
    '''ViewSet для операций с видео'''

    permission_classes = [VideoAccessPermission]
    pagination_class = PageNumberPagination

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            # Администраторы могут просматривать все видео
            return Video.objects.select_related('owner').prefetch_related('video_files')

        if user.is_authenticated:
            # Авторизованные пользователи могут просматривать опубликованные видео и свои видео
            return (
                Video.objects.filter(Q(is_published=True) | Q(owner=user))
                .select_related('owner')
                .prefetch_related('video_files')
            )

        # Неавторизованные пользователи могут только просматривать опубликованные видео
        return (
            Video.objects.filter(is_published=True)
            .select_related('owner')
            .prefetch_related('video_files')
        )

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return VideoDetailSerializer
        return VideoSerializer

    @action(detail=False, permission_classes=[StaffOnlyPermission])
    def ids(self, request):
        '''Получить все ID опубликованных видео (только для администраторов)'''
        video_ids = Video.objects.filter(is_published=True).values_list('id', flat=True)
        return Response({"video_ids": list(video_ids)})

    @action(detail=False, permission_classes=[StaffOnlyPermission])
    def statistics_subquery(self, request):
        '''Получить статистику пользователей с использованием подзапроса (только для администраторов)'''
        users_with_stats = (
            User.objects.annotate(
                likes_sum=Subquery(
                    Video.objects.filter(is_published=True, owner=OuterRef('pk'))
                    .values('owner')
                    .annotate(total=Sum('total_likes'))
                    .values('total')
                )
            )
            .values('username', 'likes_sum')
            .order_by('-likes_sum')
        )

        serializer = VideoStatisticsSerializer(users_with_stats, many=True)
        return Response(serializer.data)

    @action(detail=False, permission_classes=[StaffOnlyPermission])
    def statistics_group_by(self, request):
        '''Получить статистику пользователей с использованием group by (только для администраторов)'''
        users_with_stats = (
            User.objects.filter(videos__is_published=True)
            .annotate(likes_sum=Sum('videos__total_likes'))
            .values('username', 'likes_sum')
            .order_by('-likes_sum')
        )

        serializer = VideoStatisticsSerializer(users_with_stats, many=True)
        return Response(serializer.data)


class LikeViewSet(viewsets.ModelViewSet):
    '''ViewSet для операций с лайками'''

    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Like.objects.filter(user=self.request.user)

    @action(detail=False, methods=['post'], url_path='(?P<video_id>[^/.]+)')
    def toggle_like(self, request, video_id=None):
        '''Переключить лайк для видео с обеспечением безопасности параллелизма'''
        try:
            video = Video.objects.get(id=video_id, is_published=True)
        except Video.DoesNotExist:
            return Response(
                {'error': 'Video not found or not published'},
                status=status.HTTP_404_NOT_FOUND,
            )

        with transaction.atomic():
            # Используем select_for_update для предотвращения состояния гонки
            video = Video.objects.select_for_update().get(id=video_id)
            like, created = Like.objects.get_or_create(video=video, user=request.user)

            if created:
                # Добавить лайк
                video.total_likes += 1
                video.save()
                return Response(
                    {'message': 'Like added', 'liked': True},
                    status=status.HTTP_201_CREATED,
                )
            else:
                # Удалить лайк
                like.delete()
                video.total_likes -= 1
                video.save()
                return Response(
                    {'message': 'Like removed', 'liked': False},
                    status=status.HTTP_200_OK,
                )
