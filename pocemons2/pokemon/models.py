from django.db import models

class TeamPokemon(models.Model):
    name = models.CharField(max_length=100, unique=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name