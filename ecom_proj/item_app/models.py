from django.db import models
from user_app.models import Client
from django.core.validators import RegexValidator

# Create your models here.
class Item(models.Model):
    price = models.DecimalField(max_digits=5, decimal_places=2)
    name = models.CharField()
    category = models.CharField(
            validators=[
                RegexValidator(r'^([A-Z][a-z]+ ?)+$')
            ],
        )
    
    class Meta:
        ordering = ["id"] #model relationships/implementing relationships
        
    def __str__(self):
        return self.name