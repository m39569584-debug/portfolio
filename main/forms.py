from django import forms

from .models import Certificate, Education, Experience, Message, Profile, Project, Skill


class StyledForm(forms.ModelForm):
    """Har field par 'input' class lagata hai, taake panel mein sab khoobsurat nazar aaye."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, (forms.CheckboxInput, forms.FileInput)):
                field.widget.attrs["class"] = "input"


class ProfileForm(StyledForm):
    class Meta:
        model = Profile
        fields = ["name", "title", "about", "photo", "cv", "email", "phone", "github", "linkedin"]
        widgets = {"about": forms.Textarea(attrs={"rows": 6})}


class SkillForm(StyledForm):
    class Meta:
        model = Skill
        fields = ["name", "category", "level", "order"]
        widgets = {"level": forms.NumberInput(attrs={"min": 0, "max": 100})}


class ProjectForm(StyledForm):
    class Meta:
        model = Project
        fields = ["title", "description", "technologies", "category", "image", "github_link", "live_link"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class EducationForm(StyledForm):
    class Meta:
        model = Education
        fields = ["title", "institute", "start", "end", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class ExperienceForm(StyledForm):
    class Meta:
        model = Experience
        fields = ["role", "company", "start", "end", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class ContactForm(forms.ModelForm):
    """Portfolio ke Contact section ka form (public)."""

    class Meta:
        model = Message
        fields = ["name", "email", "message"]


class CertificateForm(StyledForm):
    class Meta:
        model = Certificate
        fields = [
            "title",
            "institute",
            "issue_date",
            "description",
            "certificate_file",
            "credential_url",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }
