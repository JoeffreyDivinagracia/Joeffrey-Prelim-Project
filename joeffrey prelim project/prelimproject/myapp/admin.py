from django.contrib import admin
from .models import WeatherPost, Comment, Like


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0


class LikeInline(admin.TabularInline):
    model = Like
    extra = 0


@admin.register(WeatherPost)
class WeatherPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'location', 'temperature', 'condition', 'created_at')
    list_filter = ('location', 'created_at')
    search_fields = ('location', 'condition', 'user__username')
    inlines = [CommentInline, LikeInline]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'post', 'created_at')
    search_fields = ('user__username', 'text')
    list_filter = ('created_at',)


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'post')
    search_fields = ('user__username',)