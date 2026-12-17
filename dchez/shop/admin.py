import re
from urllib.parse import quote
from django.contrib import admin
from django.utils.html import format_html
from .models import About, Customer, Design, Hero, Order, Review, Service

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "customer", "cut", "status", "created", "message"]
    list_editable = ["status"]
    list_filter = ["status"]

    @admin.display(description="Tell customer")
    def message(self, obj):
        d = re.sub(r"\D", "", obj.customer.phone)
        if d.startswith("0"):
            d = "234" + d[1:]
        words = {"new": "has been received", "sewing": "is now being sewn", "ready": "is ready for collection", "done": "has been delivered"}
        text = f"Hello {obj.customer.name}, your D’Chez order #{obj.id} {words[obj.status]}."
        return format_html('<a href="https://wa.me/{}?text={}" target="_blank">WhatsApp</a>', d, quote(text))

admin.site.register([Customer, Design, Hero, About, Service, Review])
admin.site.site_header = "D’Chez Studio"
