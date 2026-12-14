from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models


def validate_file_size(f):
    limit = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
    if f.size > limit:
        raise ValidationError(f"File is too large. The limit is {settings.MAX_UPLOAD_SIZE_MB} MB.")


IMAGE_EXTS = ["jpg", "jpeg", "png", "webp"]
SLIDE_EXTS = ["ppt", "pptx", "pdf", "key", "odp"]
PROJECT_FILE_EXTS = ["zip", "pdf", "pptx", "docx", "ipynb", "py", "txt", "md"]


class Profile(models.Model):
    """Your public profile. Only one is used: the first one."""

    full_name = models.CharField(max_length=120, default="Usman Khan")
    headline = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=120, blank=True)
    photo = models.ImageField(
        upload_to="profile/",
        blank=True,
        validators=[FileExtensionValidator(IMAGE_EXTS), validate_file_size],
    )
    summary = models.TextField(blank=True)
    services = models.TextField(blank=True, help_text="One service per line.")
    skills = models.TextField(blank=True, help_text="Comma-separated, e.g. Django, Python, RAG")
    education = models.TextField(blank=True, help_text="One entry per line.")
    highlights = models.TextField(blank=True, help_text="One highlight per line.")
    fiverr_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    scholar_url = models.URLField(blank=True, verbose_name="Google Scholar URL")
    cv_file = models.FileField(
        upload_to="cv/",
        blank=True,
        verbose_name="CV (PDF)",
        validators=[FileExtensionValidator(["pdf"]), validate_file_size],
    )

    def __str__(self):
        return self.full_name

    @staticmethod
    def _lines(text):
        return [line.strip() for line in text.splitlines() if line.strip()]

    @property
    def services_list(self):
        return self._lines(self.services)

    @property
    def education_list(self):
        return self._lines(self.education)

    @property
    def highlights_list(self):
        return self._lines(self.highlights)

    @property
    def skills_list(self):
        return [s.strip() for s in self.skills.split(",") if s.strip()]


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("django", "Django / Web"),
        ("ai", "AI / Machine Learning"),
        ("cv", "Computer Vision"),
        ("nlp", "NLP / LLM / RAG"),
        ("data", "Data / Automation"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="django")
    description = models.TextField()
    tech_stack = models.CharField(max_length=250, blank=True, help_text="Comma-separated, e.g. Django, PostgreSQL, PyTorch")
    image = models.ImageField(
        upload_to="projects/images/",
        blank=True,
        help_text="Screenshot or cover image",
        validators=[FileExtensionValidator(IMAGE_EXTS), validate_file_size],
    )
    file = models.FileField(
        upload_to="projects/files/",
        blank=True,
        help_text="Optional: report, code zip, notebook",
        validators=[FileExtensionValidator(PROJECT_FILE_EXTS), validate_file_size],
    )
    live_url = models.URLField(blank=True, verbose_name="Live demo link")
    repo_url = models.URLField(blank=True, verbose_name="Source code link")
    is_featured = models.BooleanField(default=False, verbose_name="Feature on home page", help_text="Featured projects show on your profile page")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]


class TeachingMaterial(models.Model):
    title = models.CharField(max_length=200)
    course = models.CharField(max_length=150, blank=True, help_text="e.g. Deep Learning, Computer Vision")
    institution = models.CharField(max_length=150, blank=True, help_text="e.g. SZABIST Islamabad")
    description = models.TextField(blank=True)
    slides = models.FileField(
        upload_to="teaching/",
        validators=[FileExtensionValidator(SLIDE_EXTS), validate_file_size],
        help_text="PowerPoint (.ppt, .pptx), PDF, Keynote or .odp",
    )
    is_public = models.BooleanField(default=True, verbose_name="Show to visitors", help_text="Untick to keep these slides private")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["course", "-created_at"]

    def __str__(self):
        return self.title

    @property
    def extension(self):
        return self.slides.name.rsplit(".", 1)[-1].upper() if self.slides else ""
