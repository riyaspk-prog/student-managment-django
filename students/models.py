from django.db import models

class Student(models.Model):
    # Unique identifier for the student - using default to handle database entry safety
    roll_number = models.CharField(max_length=50, unique=True, default="0000")
    
    # Broken up name fields matching your enterprise layout profile
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, default="")
    
    # Contact and course registration metrics
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)

    # Tells Django how to name the student object in the admin panel
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.roll_number})"