from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VideoViewSet, LikeViewSet

router = DefaultRouter()
router.register(r'videos', VideoViewSet, basename='video')
router.register(r'likes', LikeViewSet, basename='like')

urlpatterns = [
    path('v1/', include(router.urls)),
]
