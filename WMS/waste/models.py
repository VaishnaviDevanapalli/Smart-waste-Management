from django.db import models
from django.contrib.auth.models import User

class Waste(models.Model):
    area_name = models.CharField(max_length=100)
    waste_type = models.CharField(max_length=100)
    quantity = models.IntegerField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return self.area_name


class CollectedWaste(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    waste = models.ForeignKey(Waste, on_delete=models.CASCADE)
    collected_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    
class BatchStudent(models.Model):
    batch_name = models.CharField(max_length=100)
    batch_number = models.CharField(max_length=20)
    roll_number = models.CharField(max_length=20)
    student_name = models.CharField(max_length=100)

    def __str__(self):
        return self.student_name
