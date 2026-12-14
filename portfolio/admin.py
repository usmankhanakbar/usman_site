from django.contrib import admin

from .models import Profile, Project, TeachingMaterial


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "headline", "location")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "created_at")
    list_filter = ("category", "is_featured")
    search_fields = ("title", "description", "tech_stack")


@admin.register(TeachingMaterial)
class TeachingMaterialAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "institution", "is_public", "created_at")
    list_filter = ("course", "is_public")
    search_fields = ("title", "course", "description")
