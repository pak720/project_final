from django.contrib import admin

from .models import (
    Course,
    Lesson,
    Question,
    Choice,
    Submission,
    Result,
    Enrollment
)


# =========================
# Inline configurations
# =========================

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 2


# =========================
# Admin configurations
# =========================

class QuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "created_at")
    inlines = [ChoiceInline]
    search_fields = ("text",)


class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course")
    inlines = [QuestionInline]
    search_fields = ("title",)
    list_filter = ("course",)


# =========================
# Register models
# =========================

admin.site.register(Course)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
admin.site.register(Result)
admin.site.register(Enrollment)
