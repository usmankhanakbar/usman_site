from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
    path("projects/", views.project_list, name="projects"),
    path("projects/upload/", views.project_upload, name="project_upload"),
    path("projects/<int:pk>/", views.project_detail, name="project_detail"),
    path("projects/<int:pk>/edit/", views.project_upload, name="project_edit"),
    path("projects/<int:pk>/delete/", views.project_delete, name="project_delete"),
    path("teaching/", views.teaching_list, name="teaching"),
    path("teaching/upload/", views.teaching_upload, name="teaching_upload"),
    path("teaching/<int:pk>/edit/", views.teaching_upload, name="teaching_edit"),
    path("teaching/<int:pk>/delete/", views.teaching_delete, name="teaching_delete"),
]
