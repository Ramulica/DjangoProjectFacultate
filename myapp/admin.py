
# Register your models here.
from django.contrib import admin
from .models import (
    DrinkCategory, Ingredient, Stock, Drink, DrinkIngredient,
    FavoriteDrink, Review, Order, OrderItem, ActionLog, IngredientLog, CustomUser
)

# ----------------------------
# INLINE PENTRU REȚETE BĂUTURI
# ----------------------------
class DrinkIngredientInline(admin.TabularInline):
    model = DrinkIngredient
    extra = 1


# ----------------------------
# ADMIN PENTRU BĂUTURI
# ----------------------------
@admin.register(Drink)
class DrinkAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "alcohol_level", "created_at")
    list_filter = ("category", "alcohol_level", "created_at")
    search_fields = ("name", "description")
    inlines = [DrinkIngredientInline]


# ----------------------------
# ADMIN PENTRU CATEGORII
# ----------------------------
@admin.register(DrinkCategory)
class DrinkCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# ----------------------------
# ADMIN PENTRU INGREDIENTE
# ----------------------------
@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ("name", "unit")
    search_fields = ("name",)


# ----------------------------
# ADMIN PENTRU STOC
# ----------------------------
@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ("ingredient", "quantity", "updated_at")
    list_filter = ("updated_at",)
    search_fields = ("ingredient__name",)


# ----------------------------
# ADMIN PENTRU FAVORITE
# ----------------------------
@admin.register(FavoriteDrink)
class FavoriteDrinkAdmin(admin.ModelAdmin):
    list_display = ("user", "drink", "added_at")
    search_fields = ("user__username", "drink__name")
    list_filter = ("added_at",)


# ----------------------------
# ADMIN PENTRU REVIEW-URI
# ----------------------------
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("drink", "user", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("user__username", "drink__name", "comment")


# ----------------------------
# INLINE PENTRU ORDER ITEMS
# ----------------------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


# ----------------------------
# ADMIN PENTRU COMENZI
# ----------------------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("customer__username",)
    inlines = [OrderItemInline]


# ----------------------------
# ADMIN PENTRU LOG-URI USER
# ----------------------------
@admin.register(ActionLog)
class ActionLogAdmin(admin.ModelAdmin):
    list_display = ("user", "action", "timestamp")
    list_filter = ("timestamp",)
    search_fields = ("user__username", "action")


# ----------------------------
# ADMIN PENTRU LOG-URI INGREDIENTE
# ----------------------------
@admin.register(IngredientLog)
class IngredientLogAdmin(admin.ModelAdmin):
    list_display = ("ingredient", "change", "reason", "timestamp")
    list_filter = ("timestamp", "ingredient")
    search_fields = ("ingredient__name", "reason")


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "phone", "email_confirmat")
    # list_filter = ("timestamp", "ingredient")
    # search_fields = ("ingredient__name", "reason")