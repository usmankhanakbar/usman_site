from django import forms

from .models import Profile, Project, TeachingMaterial


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "full_name", "headline", "location", "photo", "summary", "services",
            "skills", "education", "highlights", "cv_file",
            "fiverr_url", "github_url", "linkedin_url", "scholar_url",
        ]
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 5}),
            "services": forms.Textarea(attrs={"rows": 6}),
            "education": forms.Textarea(attrs={"rows": 4}),
            "highlights": forms.Textarea(attrs={"rows": 5}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title", "category", "description", "tech_stack", "image", "file",
            "live_url", "repo_url", "is_featured",
        ]
        widgets = {"description": forms.Textarea(attrs={"rows": 6})}


class TeachingMaterialForm(forms.ModelForm):
    class Meta:
        model = TeachingMaterial
        fields = ["title", "course", "institution", "description", "slides", "is_public"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
