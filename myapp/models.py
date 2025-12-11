from django.db import models
from django.conf import settings
from django.utils import timezone
from django.contrib.auth.models import AbstractUser


# -----------------------------------------
# CUSTOM USER (must be at the TOP)
# -----------------------------------------
class CustomUser(AbstractUser):

    DRINKER_TYPES = [
        ("light", "Light Drinker"),
        ("moderate", "Moderate Drinker"),
        ("heavy", "Heavy Drinker"),
    ]

    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    ]

    RELATION_CHOICES = [
        ("friend", "Friend"),
        ("family", "Family"),
        ("coworker", "Coworker"),
        ("other", "Other"),
    ]

    phone = models.CharField(max_length=20, blank=True)
    drinker_type = models.CharField(max_length=20, choices=DRINKER_TYPES, blank=True)
    birthday = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    relation_to_owner = models.CharField(max_length=20, choices=RELATION_CHOICES, blank=True)
    cod = models.CharField(max_length=100, null=True, blank=True)
    email_confirmat = models.BooleanField(default=False)


    def __str__(self):
        return self.username

# -----------------------------------------
# OTHER MODELS
# -----------------------------------------

class DrinkCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=100, unique=True)
    unit = models.CharField(max_length=20, default="ml")

    kcal = models.FloatField(null=True, blank=True)
    protein = models.FloatField(null=True, blank=True)
    carbs = models.FloatField(null=True, blank=True)
    sugar = models.FloatField(null=True, blank=True)
    fat = models.FloatField(null=True, blank=True)
    alcohol_percentage = models.FloatField(null=True, blank=True)

    density = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.name


class Stock(models.Model):
    ingredient = models.OneToOneField(Ingredient, on_delete=models.CASCADE)
    quantity = models.FloatField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.ingredient.name}: {self.quantity} {self.ingredient.unit}"


class Drink(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(DrinkCategory, on_delete=models.SET_NULL, null=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="drinks/", null=True, blank=True)
    alcohol_level = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    ingredients = models.ManyToManyField(
        Ingredient,
        through="DrinkIngredient",
        related_name="drinks"
    )

    def __str__(self):
        return self.name


class DrinkIngredient(models.Model):
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE, related_name="recipe")
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    amount = models.FloatField()

    def __str__(self):
        return f"{self.drink.name} → {self.ingredient.name} ({self.amount})"


class FavoriteDrink(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "drink")

    def __str__(self):
        return f"{self.user.username} ❤️ {self.drink.name}"


class Review(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveIntegerField(default=5)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.drink.name} - {self.rating}★"


class Order(models.Model):
    STATUS_CHOICES = [
        ("pending", "În așteptare"),
        ("preparing", "Se prepară"),
        ("ready", "Gata"),
        ("served", "Servit"),
        ("cancelled", "Anulat"),
    ]

    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} ({self.status})"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    drink = models.ForeignKey(Drink, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.drink.name}"


class ActionLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} → {self.action}"


class IngredientLog(models.Model):
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    change = models.FloatField()
    reason = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ingredient.name}: {self.change} ({self.reason})"
