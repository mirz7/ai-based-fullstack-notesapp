from django.db import models
from django.utils.text import slugify
from django.utils.crypto import get_random_string
# Create your models here.
class Note(models.Model):
    CATEGORY = (('BUSSINESS', 'Business'), ('PERSONAL', 'Personal'), ('IMPORTANT', 'important'))
    title = models.CharField(max_length=100)
    body = models.TextField()
    slug = models.SlugField(unique=True,blank=True,null=True)
    category = models.CharField(max_length=15,choices=CATEGORY,default='PERSONAL')
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    def save(self,*args,**kwargs):
        if not self.slug: 
            # generate initial slug
            slug_base = slugify(self.title)
            slug = slug_base 
            #check if slug is unique and modify it as necessary
            if Note.objects.filter(slug=slug).exists():
                slug = f'{slug_base}-{get_random_string(5)}'
            self.slug = slug
        super(Note,self).save(*args,**kwargs)
