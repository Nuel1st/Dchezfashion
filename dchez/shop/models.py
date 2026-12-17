import uuid
from pathlib import Path
from django.core.validators import FileExtensionValidator
from django.db import models

def style_path(instance, filename):
    return f"styles/{uuid.uuid4().hex}{Path(filename).suffix.lower()}"

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, unique=True)
    joined = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} ({self.phone})"

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    cut = models.CharField(max_length=1, choices=[("m", "Men"), ("f", "Women")])
    unit = models.CharField(max_length=6, choices=[("inches", "inches"), ("cm", "cm")])
    measurements = models.JSONField()
    notes = models.TextField(blank=True, max_length=1000)
    style = models.ImageField(upload_to=style_path, blank=True)
    status = models.CharField(max_length=10, default="new",
        choices=[("new", "New"), ("sewing", "Sewing"), ("ready", "Ready"), ("done", "Delivered")])
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True, null=True)

class Design(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="designs/")
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created"]
    def __str__(self):
        return self.name

class Hero(models.Model):
    image = models.ImageField(upload_to="hero/", blank=True)
    video = models.FileField(upload_to="hero/", blank=True,
        validators=[FileExtensionValidator(["mp4", "webm"])])

class About(models.Model):
    owner_name = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to="about/", blank=True)
    years = models.PositiveIntegerField(default=0, help_text="Years of experience")
    story = models.TextField(blank=True, help_text="Her story and what makes her work special")

class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.CharField(max_length=50, help_text="e.g. From ₦25,000")
    days = models.CharField(max_length=50, blank=True, help_text="e.g. 5 to 7 days")
    note = models.CharField(max_length=150, blank=True)
    position = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["position", "id"]
    def __str__(self):
        return self.name

class Review(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(max_length=400)
    show = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created"]
    def __str__(self):
        return self.name
