from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField()
    price= models.DecimalField(max_digits=10,decimal_places=2)
    qty = models.IntegerField()
    
#p1 = product(name='laptop',category=' electronics',price=999.99,qty=10)
    def __str__(self):
        return self.name + "-"+ self.category