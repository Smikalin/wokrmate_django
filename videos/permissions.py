from rest_framework import permissions


class VideoAccessPermission(permissions.BasePermission):
    '''
    Пользовательские права доступа к видео:
    - Неавторизованные пользователи могут только просматривать опубликованные видео
    - Авторизованные пользователи могут просматривать опубликованные видео и свои видео
    - Администраторы могут просматривать все видео
    '''

    def has_permission(self, request, view):
        # Администраторы могут просматривать все видео
        if request.user.is_staff:
            return True

        # Неавторизованные пользователи могут только просматривать опубликованные видео
        if not request.user.is_authenticated:
            return request.method in permissions.SAFE_METHODS

        return True

    def has_object_permission(self, request, view, obj):
        # Администраторы могут просматривать все видео
        if request.user.is_staff:
            return True

        # Неавторизованные пользователи могут только просматривать опубликованные видео
        if not request.user.is_authenticated:
            return obj.is_published

        # Авторизованные пользователи могут просматривать опубликованные видео и свои видео
        return obj.is_published or obj.owner == request.user


class StaffOnlyPermission(permissions.BasePermission):
    '''Права доступа только для администраторов'''

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_staff
