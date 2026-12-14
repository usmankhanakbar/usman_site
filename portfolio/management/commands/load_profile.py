from django.core.management.base import BaseCommand

from portfolio.models import Profile

PROFILE = dict(
    full_name="Usman Khan",
    headline="Django & Python Developer | AI / Machine Learning Engineer | PhD, Computer Engineering",
    location="Rawalpindi, Pakistan · Available for remote projects worldwide",
    summary=(
        "PhD Computer Engineer and Python expert who builds reliable web applications with Django "
        "and adds real intelligence to them: machine learning models, computer vision, NLP and "
        "RAG-based assistants. 17+ years of engineering experience delivering mission-critical "
        "systems under strict quality and safety standards, plus 10 peer-reviewed publications in AI."
    ),
    services="\n".join([
        "Django web applications: custom websites, admin dashboards, authentication",
        "REST APIs for web and mobile apps",
        "AI-powered web apps: ML and deep learning models behind a Django interface",
        "RAG and LLM chatbots that answer from your own documents",
        "Computer vision: detection, segmentation, counting, 3D reconstruction",
        "NLP: text classification and sentiment analysis with BERT",
        "Python data work: web scraping, analysis, automation",
        "Bug fixing and improvements for Python and Django projects",
    ]),
    skills=(
        "Python, Django, REST APIs, MySQL, Deep Learning, Computer Vision, NLP, Generative AI, "
        "GANs, BERT, DETR, RAG, Transfer Learning, PyCUDA, Open3D, Data Analysis, Web Scraping, "
        "Java, C++, Android"
    ),
    education="\n".join([
        "PhD, Computer Engineering — University of Engineering and Technology, Taxila (CGPA 3.78/4.00)",
        "MS, Electrical Engineering — University of Engineering and Technology, Taxila (CGPA 3.78/4.00)",
        "BE, Avionics — National University of Sciences and Technology (NUST), 4th in class",
    ]),
    highlights="\n".join([
        "10 peer-reviewed publications in AI, computer vision and NLP",
        "Reviewer for Springer Nature journals",
        "Session Chair, ISCMI 2025, Rio de Janeiro, Brazil",
        "Visiting Faculty, Foundation University & SZABIST Islamabad",
        "17+ years of engineering and technical leadership in the Defense Forces",
    ]),
)


class Command(BaseCommand):
    help = "Create (or refresh) the site profile with Usman Khan's CV details. Keeps any uploaded photo."

    def handle(self, *args, **options):
        profile = Profile.objects.first()
        if profile is None:
            Profile.objects.create(**PROFILE)
            self.stdout.write(self.style.SUCCESS("Profile created."))
        else:
            for key, value in PROFILE.items():
                setattr(profile, key, value)
            profile.save()
            self.stdout.write(self.style.SUCCESS("Profile updated."))
