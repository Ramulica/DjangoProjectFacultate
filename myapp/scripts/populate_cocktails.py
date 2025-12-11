# from myapp.models import Drink, Ingredient, DrinkIngredient, DrinkCategory
# from django.db import transaction

# print("🍹 Starting database seeding...")


# # =====================================================
# # Helper functions
# # =====================================================

# def get_ing(name, unit="ml", kcal=None, alcohol=None):
#     """Creates or gets an ingredient safely."""
#     ing, _ = Ingredient.objects.get_or_create(
#         name=name,
#         defaults={
#             "unit": unit,
#             "kcal": kcal,
#             "alcohol_percentage": alcohol,
#         }
#     )
#     return ing


# def create_drink(name, category, ingredients_dict):
#     """Creates a drink and sets its ingredient amounts."""
#     drink, _ = Drink.objects.get_or_create(name=name, category=category)
#     DrinkIngredient.objects.filter(drink=drink).delete()

#     for ing_name, amount in ingredients_dict.items():
#         ing = Ingredient.objects.get(name=ing_name)
#         DrinkIngredient.objects.create(
#             drink=drink,
#             ingredient=ing,
#             amount=amount
#         )

#     return drink


# # =====================================================
# # Categories
# # =====================================================

# cat_cocktail, _ = DrinkCategory.objects.get_or_create(name="Cocktail Clasic")
# cat_beer, _ = DrinkCategory.objects.get_or_create(name="Bere")
# cat_wine, _ = DrinkCategory.objects.get_or_create(name="Vin")

# print("✔ Categories created.")


# # =====================================================
# # Base & extra ingredients
# # =====================================================

# all_ingredients = [
#     ("Tequila", "ml", 231, 40),
#     ("Triple Sec", "ml", 250, 30),
#     ("Lime Juice", "ml", 25, 0),
#     ("White Rum", "ml", 231, 40),
#     ("Sugar Syrup", "ml", 300, 0),
#     ("Mint Leaves", "buc", 1, 0),
#     ("Whiskey", "ml", 250, 40),
#     ("Angostura Bitters", "ml", 105, 45),
#     ("Gin", "ml", 263, 40),
#     ("Vermouth Rosso", "ml", 140, 15),
#     ("Vodka", "ml", 231, 40),
#     ("Cranberry Juice", "ml", 46, 0),
#     ("Orange Liqueur", "ml", 240, 30),
#     ("Ginger Beer", "ml", 48, 0),
#     ("Coconut Cream", "ml", 330, 0),
#     ("Pineapple Juice", "ml", 52, 0),
#     ("Campari", "ml", 120, 24),
#     ("Egg White", "ml", 52, 0),
#     ("Soda Water", "ml", 0, 0),

#     # Missing ingredients
#     ("Cherry Liqueur", "ml", 240, 25),
#     ("Lemonade", "ml", 40, 0),

#     # Extra ingredients
#     ("Orange Juice", "ml", 45, 0),
#     ("Cola", "ml", 42, 0),
#     ("Coffee Liqueur", "ml", 280, 20),
#     ("Irish Cream", "ml", 327, 17),
#     ("Prosecco", "ml", 75, 12),
#     ("Aperol", "ml", 135, 11),
#     ("Blue Curacao", "ml", 240, 25),
#     ("Amaretto", "ml", 280, 28),
#     ("Peach Schnapps", "ml", 190, 20),
#     ("Grenadine", "ml", 320, 0),
#     ("Tomato Juice", "ml", 17, 0),
#     ("Worcestershire Sauce", "ml", 50, 0),
#     ("Tabasco", "ml", 20, 0),
#     ("Salt", "g", 0, 0),
#     ("Pepper", "g", 0, 0),

#     # Beer ingredients
#     ("Heineken Beer", "ml", 43, 5),
#     ("Timisoreana Beer", "ml", 45, 5),

#     # Wine ingredients
#     ("White Wine", "ml", 82, 12),
#     ("Red Wine", "ml", 85, 13),
#     ("Rose Wine", "ml", 80, 12),
# ]

# for name, unit, kcal, alc in all_ingredients:
#     get_ing(name, unit, kcal, alc)

# print("✔ All ingredients created.")


# # =====================================================
# # Classic cocktails
# # =====================================================

# cocktails = {
#     "Margarita": {
#         "Tequila": 50,
#         "Triple Sec": 20,
#         "Lime Juice": 30,
#     },
#     "Mojito": {
#         "White Rum": 50,
#         "Lime Juice": 30,
#         "Sugar Syrup": 20,
#         "Mint Leaves": 6,
#         "Soda Water": 100,
#     },
#     "Old Fashioned": {
#         "Whiskey": 50,
#         "Sugar Syrup": 10,
#         "Angostura Bitters": 2,
#     },
#     "Daiquiri": {
#         "White Rum": 60,
#         "Lime Juice": 30,
#         "Sugar Syrup": 15,
#     },
#     "Martini": {
#         "Gin": 60,
#         "Vermouth Rosso": 10,
#     },
#     "Cosmopolitan": {
#         "Vodka": 45,
#         "Triple Sec": 15,
#         "Cranberry Juice": 30,
#         "Lime Juice": 15,
#     },
#     "Moscow Mule": {
#         "Vodka": 50,
#         "Lime Juice": 20,
#         "Ginger Beer": 120,
#     },
#     "Pina Colada": {
#         "White Rum": 50,
#         "Coconut Cream": 30,
#         "Pineapple Juice": 90,
#     },
#     "Negroni": {
#         "Gin": 30,
#         "Campari": 30,
#         "Vermouth Rosso": 30,
#     },
#     "Whiskey Sour": {
#         "Whiskey": 50,
#         "Lime Juice": 25,
#         "Sugar Syrup": 15,
#         "Egg White": 15,
#     },
# }

# for name, recipe in cocktails.items():
#     create_drink(name, cat_cocktail, recipe)

# print("✔ Classic cocktails added.")


# # =====================================================
# # Beer products
# # =====================================================

# beer_items = {
#     "Heineken PET 2L": {"Heineken Beer": 2000},
#     "Timisoreana PET 2.5L": {"Timisoreana Beer": 2500},
# }

# for name, ing in beer_items.items():
#     create_drink(name, cat_beer, ing)

# print("✔ Beer products added.")


# # =====================================================
# # Wine products
# # =====================================================

# wine_items = {
#     "Vin Alb 750ml": {"White Wine": 750},
#     "Vin Rosu 750ml": {"Red Wine": 750},
#     "Vin Rose 750ml": {"Rose Wine": 750},
# }

# for name, ing in wine_items.items():
#     create_drink(name, cat_wine, ing)

# print("✔ Wine products added.")


# # =====================================================
# # 20 New cocktails
# # =====================================================

# more_cocktails = {
#     "Aperol Spritz": {
#         "Aperol": 60, "Prosecco": 90, "Soda Water": 60,
#     },
#     "Blue Lagoon": {
#         "Vodka": 40, "Blue Curacao": 20, "Lemonade": 120,
#     },
#     "Sex on the Beach": {
#         "Vodka": 40, "Peach Schnapps": 20, "Orange Juice": 60, "Cranberry Juice": 60,
#     },
#     "Amaretto Sour": {
#         "Amaretto": 50, "Lime Juice": 25, "Sugar Syrup": 15,
#     },
#     "Bloody Mary": {
#         "Vodka": 50, "Tomato Juice": 150, "Worcestershire Sauce": 5,
#         "Tabasco": 2, "Salt": 1, "Pepper": 1,
#     },
#     "Espresso Martini": {
#         "Vodka": 40, "Coffee Liqueur": 20, "Sugar Syrup": 10,
#     },
#     "Black Russian": {
#         "Vodka": 50, "Coffee Liqueur": 20,
#     },
#     "White Russian": {
#         "Vodka": 40, "Coffee Liqueur": 20, "Irish Cream": 30,
#     },
#     "Bellini": {
#         "Peach Schnapps": 30, "Prosecco": 90,
#     },
#     "Tequila Sunrise": {
#         "Tequila": 50, "Orange Juice": 90, "Grenadine": 10,
#     },
#     "Caipirinha": {
#         "White Rum": 50, "Sugar Syrup": 20, "Lime Juice": 20,
#     },
#     "Mai Tai": {
#         "White Rum": 40, "Orange Liqueur": 15, "Lime Juice": 15,
#         "Sugar Syrup": 10, "Grenadine": 5,
#     },
#     "Paloma": {
#         "Tequila": 50, "Lime Juice": 20, "Soda Water": 100,
#     },
#     "Sidecar": {
#         "Whiskey": 40, "Orange Liqueur": 20, "Lime Juice": 20,
#     },
#     "Tom Collins": {
#         "Gin": 50, "Lime Juice": 25, "Sugar Syrup": 20, "Soda Water": 80,
#     },
#     "French 75": {
#         "Gin": 30, "Lime Juice": 15, "Sugar Syrup": 10, "Prosecco": 60,
#     },
#     "Singapore Sling": {
#         "Gin": 30, "Cherry Liqueur": 15, "Lime Juice": 20,
#         "Grenadine": 10, "Soda Water": 80,
#     },
#     "Hurricane": {
#         "White Rum": 40, "Orange Juice": 40, "Grenadine": 10,
#     },
#     "Whiskey Highball": {
#         "Whiskey": 50, "Soda Water": 120,
#     },
#     "Irish Coffee": {
#         "Irish Cream": 50, "Coffee Liqueur": 20,
#     },
# }

# for name, recipe in more_cocktails.items():
#     create_drink(name, cat_cocktail, recipe)

# print("✔ 20 new cocktails added.")
# print("🍸 All drinks + ingredients imported successfully!")

from django.core.mail import send_mail

send_mail(
    subject="Test trimitere email Project Sumatra",
    message="Dacă vezi acest mesaj, configurarea emailului funcționează perfect!",
    from_email="projectsumatra9@gmail.com",
    recipient_list=["adresa.ta.reală@gmail.com"],
)

