from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ProfileForm, ProjectForm, TeachingMaterialForm
from .models import Profile, Project, TeachingMaterial


def home(request):
    profile = Profile.objects.first()
    featured = Project.objects.filter(is_featured=True)[:3]
    return render(request, "portfolio/home.html", {"profile": profile, "featured": featured})


@login_required
def profile_edit(request):
    profile = Profile.objects.first() or Profile()
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("home")
    return render(request, "portfolio/form.html", {
        "form": form, "heading": "Edit profile", "cancel_url": "home",
    })


# ---------- Projects ----------

def project_list(request):
    category = request.GET.get("category", "")
    projects = Project.objects.all()
    if category:
        projects = projects.filter(category=category)
    return render(request, "portfolio/project_list.html", {
        "projects": projects,
        "categories": Project.CATEGORY_CHOICES,
        "active_category": category,
    })


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, "portfolio/project_detail.html", {"project": project})


@login_required
def project_upload(request, pk=None):
    project = get_object_or_404(Project, pk=pk) if pk else None
    form = ProjectForm(request.POST or None, request.FILES or None, instance=project)
    if request.method == "POST" and form.is_valid():
        saved = form.save()
        messages.success(request, f"Project “{saved.title}” saved.")
        return redirect("project_detail", pk=saved.pk)
    return render(request, "portfolio/form.html", {
        "form": form,
        "heading": "Edit project" if project else "Upload a new project",
        "cancel_url": "projects",
    })


@login_required
@require_POST
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.image.delete(save=False)
    project.file.delete(save=False)
    project.delete()
    messages.success(request, "Project deleted.")
    return redirect("projects")


# ---------- Teaching slides ----------

def teaching_list(request):
    materials = TeachingMaterial.objects.all()
    if not request.user.is_authenticated:
        materials = materials.filter(is_public=True)
    return render(request, "portfolio/teaching_list.html", {"materials": materials})


@login_required
def teaching_upload(request, pk=None):
    material = get_object_or_404(TeachingMaterial, pk=pk) if pk else None
    form = TeachingMaterialForm(request.POST or None, request.FILES or None, instance=material)
    if request.method == "POST" and form.is_valid():
        saved = form.save()
        messages.success(request, f"Slides “{saved.title}” saved.")
        return redirect("teaching")
    return render(request, "portfolio/form.html", {
        "form": form,
        "heading": "Edit slides" if material else "Upload teaching slides",
        "cancel_url": "teaching",
    })


@login_required
@require_POST
def teaching_delete(request, pk):
    material = get_object_or_404(TeachingMaterial, pk=pk)
    material.slides.delete(save=False)
    material.delete()
    messages.success(request, "Slides deleted.")
    return redirect("teaching")
