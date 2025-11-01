from django.db import models

# Create your models here.
class Food(models.Model):
    name = models.CharField(max_length=50)
    describe = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.BooleanField()
    category = models.CharField(choices=[
        ('salads', 'Salads'),
        ('maindishes', 'Main Dishes'),
        ('desserts', 'Desserts'),
        ('beverages', 'Beverages')
    ])
    image = models.ImageField(upload_to='images/', blank=True, null=False)
    
