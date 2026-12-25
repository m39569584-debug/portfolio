from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100, default="Naeema")
    title = models.CharField(max_length=150, default="Python Django Frontend Developer")
    about = models.TextField(blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    cv = models.FileField(upload_to="cv/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("Frontend", "Frontend"),
        ("Backend", "Backend"),
        ("Tools", "Tools"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="Frontend")
    level = models.PositiveIntegerField(default=70)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("django", "Django"),
        ("flask", "Flask"),
        ("frontend", "Frontend"),
    ]
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    technologies = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="frontend")
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Education(models.Model):
    title = models.CharField(max_length=150)
    institute = models.CharField(max_length=150, default="Tec n Soul")
    start = models.CharField(max_length=30, blank=True)
    end = models.CharField(max_length=30, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title


class Experience(models.Model):
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150, default="Tec n Soul")
    start = models.CharField(max_length=30, blank=True)
    end = models.CharField(max_length=30, blank=True, default="Present")
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.role


class Message(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.email}"

class Certificate(models.Model):
    title = models.CharField(max_length=150)
    institute = models.CharField(max_length=150, blank=True)
    issue_date = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    certificate_file = models.FileField(
        upload_to="certificates/",
        blank=True,
        null=True
    )
    credential_url = models.URLField(blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title
