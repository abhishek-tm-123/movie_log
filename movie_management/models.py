from django.db import models

# Create your models here.


class Movie(models.Model):
    # {'id': 1, 'title': 'kgf', 'year': 2018, 'run_time': 160, 'rating': 8}
    title = models.CharField(max_length=200)
    
    year = models.PositiveIntegerField()
    
    run_time = models.PositiveIntegerField()
    
    rating = models.PositiveIntegerField()
    
    director = models.CharField(max_length=200)
    
    def __str__(self):
        return f"{self.title}"
    
    