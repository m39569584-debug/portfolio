from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import (
    CertificateForm,
    ContactForm,
    EducationForm,
    ExperienceForm,
    ProfileForm,
    ProjectForm,
    SkillForm,
)
from .models import Certificate, Education, Experience, Message, Profile, Project, Skill

# Sirf staff (aap ka admin account) panel khol sakta hai
panel = staff_member_required(login_url="dashboard_login")


# ---------------------------------------------------------------
# PUBLIC PORTFOLIO
# ---------------------------------------------------------------

def home(request):
    context = {
        "profile": Profile.objects.first(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
        "education_list": Education.objects.all(),
        "certificates": Certificate.objects.all(),
        "experience_list": Experience.objects.all(),
        "form": ContactForm(),
    }
    return render(request, "index.html", context)


@require_POST
def contact_submit(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Thank you! Your message has been sent.")
    else:
        messages.error(request, "Please fill the form correctly.")
    return redirect("/#contact")


# ---------------------------------------------------------------
# DASHBOARD HELPERS
# ---------------------------------------------------------------

def _crud(request, model, form_class, template, url_name, pk=None):
    """Add aur Edit ek hi page par: pk ho to edit, warna naya banta hai."""
    instance = get_object_or_404(model, pk=pk) if pk else None
    if request.method == "POST":
        form = form_class(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, "Saved.")
            return redirect(url_name)
    else:
        form = form_class(instance=instance)
    context = {"form": form, "items": model.objects.all(), "editing": instance}
    return render(request, template, context)


def _delete(request, model, pk, url_name):
    get_object_or_404(model, pk=pk).delete()
    messages.success(request, "Deleted.")
    return redirect(url_name)


# ---------------------------------------------------------------
# DASHBOARD PAGES
# ---------------------------------------------------------------

@panel
def overview(request):
    counts = {
        "projects": Project.objects.count(),
        "skills": Skill.objects.count(),
        "education": Education.objects.count(),
        "experience": Experience.objects.count(),
        "messages": Message.objects.count(),
        "unread": Message.objects.filter(is_read=False).count(),
    }
    context = {"counts": counts, "recent": Message.objects.all()[:5]}
    return render(request, "dashboard/overview.html", context)


@panel
def profile(request):
    obj = Profile.objects.first() or Profile()
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile saved.")
            return redirect("dashboard_profile")
    else:
        form = ProfileForm(instance=obj)
    return render(request, "dashboard/profile.html", {"form": form, "profile": obj})


# Skills
@panel
def skills(request, pk=None):
    return _crud(request, Skill, SkillForm, "dashboard/skills.html", "dashboard_skills", pk)


@panel
@require_POST
def skill_delete(request, pk):
    return _delete(request, Skill, pk, "dashboard_skills")


# Projects
@panel
def projects(request, pk=None):
    return _crud(request, Project, ProjectForm, "dashboard/projects.html", "dashboard_projects", pk)


@panel
@require_POST
def project_delete(request, pk):
    return _delete(request, Project, pk, "dashboard_projects")


# Education
@panel
def education(request, pk=None):
    return _crud(request, Education, EducationForm, "dashboard/education.html", "dashboard_education", pk)


@panel
@require_POST
def education_delete(request, pk):
    return _delete(request, Education, pk, "dashboard_education")


# Experience
@panel
def experience(request, pk=None):
    return _crud(request, Experience, ExperienceForm, "dashboard/experience.html", "dashboard_experience", pk)


@panel
@require_POST
def experience_delete(request, pk):
    return _delete(request, Experience, pk, "dashboard_experience")


# Messages
@panel
def inbox(request):
    return render(request, "dashboard/messages.html", {"items": Message.objects.all()})


@panel
@require_POST
def message_toggle(request, pk):
    msg = get_object_or_404(Message, pk=pk)
    msg.is_read = not msg.is_read
    msg.save()
    return redirect("dashboard_messages")


@panel
@require_POST
def message_delete(request, pk):
    return _delete(request, Message, pk, "dashboard_messages")


# Certificates
@panel
def certificates(request, pk=None):
    return _crud(
        request,
        Certificate,
        CertificateForm,
        "dashboard/certificates.html",
        "dashboard_certificates",
        pk,
    )


@panel
@require_POST
def certificate_delete(request, pk):
    return _delete(request, Certificate, pk, "dashboard_certificates")
