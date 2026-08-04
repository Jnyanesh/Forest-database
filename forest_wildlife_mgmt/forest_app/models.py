from django.db import models

class ForestZone(models.Model):
    name = models.CharField(max_length=100)
    latitude = models.FloatField(default=0.0)
    longitude = models.FloatField(default=0.0)

    def __str__(self):
        return self.name
    
class ConservationStatus(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Animal(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100)
    zone = models.ForeignKey(ForestZone, on_delete=models.CASCADE)
    conservation_status = models.ForeignKey(ConservationStatus, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
class Ranger(models.Model):
    name = models.CharField(max_length=100)
    ranger_id = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    zone = models.ForeignKey(ForestZone, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class ConservationActivity(models.Model):
    activity_name = models.CharField(max_length=100)
    description = models.TextField()
    conservation_status = models.ForeignKey(ConservationStatus, on_delete=models.CASCADE)

    def __str__(self):
        return self.activity_name

