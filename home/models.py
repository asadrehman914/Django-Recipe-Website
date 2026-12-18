

from django.db import models


class Recipe(models.Model):

    CATEGORY_CHOICES = [
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES,
        default='Other'
    )

    image = models.ImageField(
        upload_to='recipes/',
        blank=True,
        null=True
    )

    description = models.TextField()
    ingredients = models.TextField()
    instructions = models.TextField()

    cooking_time = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
