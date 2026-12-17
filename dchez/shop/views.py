import re
from django import forms
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import About, Customer, Design, Hero, Order, Review, Service

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["cut", "unit", "measurements", "notes", "style"]

def home(request):
    return render(request, "index.html", {"designs": Design.objects.all()[:12], "heroes": Hero.objects.all(), "about": About.objects.last(),
        "services": Service.objects.all(), "reviews": Review.objects.filter(show=True)[:9]})

def fail(message):
    return JsonResponse({"error": message}, status=400)

def get_customer(data):
    name = data.get("name", "").strip()[:100]
    phone = re.sub(r"[^\d+]", "", data.get("phone", ""))
    if not name or not 7 <= len(phone) <= 20:
        return None
    digits = re.sub(r"\D", "", phone)
    if len(digits) >= 10:
        found = Customer.objects.filter(phone__endswith=digits[-10:]).first()
        if found:
            return found
    return Customer.objects.get_or_create(phone=phone, defaults={"name": name})[0]

@require_POST
def register(request):
    if not get_customer(request.POST):
        return fail("Enter your name and a valid phone number.")
    return JsonResponse({"ok": True})

@require_POST
def order(request):
    form = OrderForm(request.POST, request.FILES)
    if not form.is_valid() or not isinstance(form.cleaned_data["measurements"], dict):
        return fail("Enter your measurements and check your photo.")
    style = form.cleaned_data.get("style")
    if style and style.size > 5 * 1024 * 1024:
        return fail("Choose a photo under 5 MB.")
    customer = get_customer(request.POST)
    if not customer:
        return fail("Enter your name and a valid phone number.")
    saved = form.save(commit=False)
    saved.customer = customer
    saved.save()
    url = request.build_absolute_uri(saved.style.url) if saved.style else ""
    return JsonResponse({"id": saved.id, "style": url})


STEPS = [("new", "Received"), ("sewing", "Sewing"), ("ready", "Ready for collection"), ("done", "Delivered")]

@require_POST
def track(request):
    digits = re.sub(r"\D", "", request.POST.get("phone", ""))
    number = re.sub(r"\D", "", request.POST.get("order", ""))
    if len(digits) < 10 or not number or len(number) > 9:
        return fail("Enter the phone number you registered with and your order number.")
    found = Order.objects.filter(id=int(number), customer__phone__endswith=digits[-10:]).first()
    if not found:
        return fail("We couldn't find that order. Check your phone and order number.")
    keys = [k for k, _ in STEPS]
    return JsonResponse({"id": found.id, "steps": [l for _, l in STEPS], "step": keys.index(found.status),
        "updated": (found.updated or found.created).strftime("%d %b %Y")})
