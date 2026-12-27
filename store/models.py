from django.db import models
from accounts.models import User
from django.utils import timezone


class SoftDelete(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)


    def delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()


    def hard_delete(self):
        return super().delete()

    class Meta:
        abstract = True



class Category(SoftDelete):
    name = models.CharField(max_length=150)


class Product(SoftDelete):
    name = models.CharField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    