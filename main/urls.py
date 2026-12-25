from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    # Public portfolio
    path("", views.home, name="home"),
    path("contact/", views.contact_submit, name="contact_submit"),

    # Dashboard login / logout
    path(
        "dashboard/login/",
        auth_views.LoginView.as_view(
            template_name="dashboard/login.html",
            redirect_authenticated_user=True,
        ),
        name="dashboard_login",
    ),
    path("dashboard/logout/", auth_views.LogoutView.as_view(), name="dashboard_logout"),

    # Dashboard pages
    path("dashboard/", views.overview, name="dashboard_overview"),
    path("dashboard/profile/", views.profile, name="dashboard_profile"),

    # Skills
    path("dashboard/skills/", views.skills, name="dashboard_skills"),
    path("dashboard/skills/<int:pk>/edit/", views.skills, name="dashboard_skill_edit"),
    path("dashboard/skills/<int:pk>/delete/", views.skill_delete, name="dashboard_skill_delete"),

    # Projects
    path("dashboard/projects/", views.projects, name="dashboard_projects"),
    path("dashboard/projects/<int:pk>/edit/", views.projects, name="dashboard_project_edit"),
    path("dashboard/projects/<int:pk>/delete/", views.project_delete, name="dashboard_project_delete"),

    # Education
    path("dashboard/education/", views.education, name="dashboard_education"),
    path("dashboard/education/<int:pk>/edit/", views.education, name="dashboard_education_edit"),
    path("dashboard/education/<int:pk>/delete/", views.education_delete, name="dashboard_education_delete"),

    # Experience
    path("dashboard/experience/", views.experience, name="dashboard_experience"),
    path("dashboard/experience/<int:pk>/edit/", views.experience, name="dashboard_experience_edit"),
    path("dashboard/experience/<int:pk>/delete/", views.experience_delete, name="dashboard_experience_delete"),

    # Messages
    path("dashboard/messages/", views.inbox, name="dashboard_messages"),
    path("dashboard/messages/<int:pk>/toggle/", views.message_toggle, name="dashboard_message_toggle"),
    path("dashboard/messages/<int:pk>/delete/", views.message_delete, name="dashboard_message_delete"),

    # Certificates
    path("dashboard/certificates/", views.certificates, name="dashboard_certificates"),
    path("dashboard/certificates/<int:pk>/edit/", views.certificates, name="dashboard_certificate_edit"),
    path("dashboard/certificates/<int:pk>/delete/", views.certificate_delete, name="dashboard_certificate_delete"),
]
