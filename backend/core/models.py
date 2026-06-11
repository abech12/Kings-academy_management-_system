from django.db import models

class StaffMember(models.Model):
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    department = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='staff/', null=True, blank=True)
    bio = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    
    def __str__(self):
        return self.name

class NewsEvent(models.Model):
    TYPES = [
        ('news', 'News'),
        ('event', 'Event'),
    ]
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=10, choices=TYPES)
    content = models.TextField()
    date = models.DateTimeField()
    image = models.ImageField(upload_to='news/', null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class GalleryImage(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=100)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class Inquiry(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_responded = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
