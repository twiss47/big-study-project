from django.contrib import admin
from .models import (
    Category, Subject, Course, Module, Topic,
    TextContent, VideoContent, ImageContent, FileContent, Teacher
)


# -------------------------
# Category, Subject, Course, Module
# -------------------------



@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'profession', 'image')  
    search_fields = ('full_name', 'profession')

    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'course_count')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'teacher', 'student_count', 'duration', 'price', 'rating')
    list_filter = ('subject',)
    search_fields = ('title', 'teacher')


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order', 'time_length', 'rating')
    list_filter = ('course',)
    ordering = ('order',)


# -------------------------
# Content Inlines
# -------------------------
class TextContentInline(admin.StackedInline):
    model = TextContent
    extra = 1


class VideoContentInline(admin.StackedInline):
    model = VideoContent
    extra = 1


class ImageContentInline(admin.StackedInline):
    model = ImageContent
    extra = 1


class FileContentInline(admin.StackedInline):
    model = FileContent
    extra = 1


# -------------------------
# Topic Admin
# -------------------------
@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'module', 'order')
    list_filter = ('module',)
    ordering = ('order',)
    inlines = [TextContentInline, VideoContentInline, ImageContentInline, FileContentInline]
