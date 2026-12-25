
from django.db import models


class Questionnaire(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField()

    about = models.TextField(blank=True)
    likes = models.TextField(blank=True)
    dislikes = models.TextField(blank=True)
    hobbies = models.TextField(blank=True)
    favorite_music = models.TextField(blank=True)
    favorite_food = models.TextField(blank=True)
    dreams = models.TextField(blank=True)
    communication = models.TextField(blank=True)
    wishes = models.TextField(blank=True)
    opinion_about_me = models.TextField(blank=True)
    things_to_try_together = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
