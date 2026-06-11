from django.contrib import admin
from .models import StaffMember, NewsEvent, GalleryImage, Inquiry

admin.site.register(StaffMember)
admin.site.register(NewsEvent)
admin.site.register(GalleryImage)
admin.site.register(Inquiry)