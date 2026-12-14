import shutil
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Profile, Project, TeachingMaterial

TEMP_MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class SiteTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP_MEDIA, ignore_errors=True)

    def setUp(self):
        call_command("load_profile", verbosity=0)
        self.user = User.objects.create_user("usman", password="s3cret-pass-123")

    def test_public_pages_load(self):
        for name in ["home", "projects", "teaching", "login"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)
        self.assertContains(self.client.get(reverse("home")), "Usman Khan")

    def test_upload_requires_login(self):
        for name in ["project_upload", "teaching_upload", "profile_edit"]:
            r = self.client.get(reverse(name))
            self.assertEqual(r.status_code, 302)
            self.assertIn(reverse("login"), r.url)

    def test_upload_project(self):
        self.client.login(username="usman", password="s3cret-pass-123")
        r = self.client.post(reverse("project_upload"), {
            "title": "RAG Chatbot", "category": "nlp", "description": "Answers from PDFs.",
            "tech_stack": "Django, LangChain", "is_featured": "on",
        })
        project = Project.objects.get()
        self.assertRedirects(r, reverse("project_detail", args=[project.pk]))
        self.assertContains(self.client.get(reverse("home")), "RAG Chatbot")

    def test_upload_slides_and_reject_bad_type(self):
        self.client.login(username="usman", password="s3cret-pass-123")
        good = SimpleUploadedFile("lecture1.pptx", b"fake pptx bytes")
        r = self.client.post(reverse("teaching_upload"), {
            "title": "Intro to CNNs", "course": "Deep Learning", "slides": good, "is_public": "on",
        })
        self.assertRedirects(r, reverse("teaching"))
        self.assertEqual(TeachingMaterial.objects.count(), 1)

        bad = SimpleUploadedFile("virus.exe", b"nope")
        r = self.client.post(reverse("teaching_upload"), {"title": "Bad", "slides": bad})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(TeachingMaterial.objects.count(), 1)

    def test_hidden_slides_not_shown_to_visitors(self):
        TeachingMaterial.objects.create(
            title="Secret deck", slides=SimpleUploadedFile("s.pdf", b"x"), is_public=False
        )
        self.assertNotContains(self.client.get(reverse("teaching")), "Secret deck")
        self.client.login(username="usman", password="s3cret-pass-123")
        self.assertContains(self.client.get(reverse("teaching")), "Secret deck")

    def test_profile_photo_upload(self):
        from io import BytesIO
        from PIL import Image
        buf = BytesIO()
        Image.new("RGB", (40, 40), "teal").save(buf, "PNG")
        photo = SimpleUploadedFile("me.png", buf.getvalue(), content_type="image/png")
        self.client.login(username="usman", password="s3cret-pass-123")
        p = Profile.objects.get()
        r = self.client.post(reverse("profile_edit"), {
            "full_name": p.full_name, "headline": p.headline, "photo": photo,
        })
        self.assertRedirects(r, reverse("home"))
        self.assertTrue(Profile.objects.get().photo.name.startswith("profile/"))
