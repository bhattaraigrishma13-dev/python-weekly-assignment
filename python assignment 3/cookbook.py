'''
Program: cookbook.py
Course: FODS
Assignment: 3(Question no.6)
Description: Creates Dish and Cookbook classes to manage recipes.
'''
class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
     self.dish_id = dish_id
     self.dish_name = dish_name
     self.ingredients = ingredients
     self.instructions = instructions
    def display(self):
        print("\nDish ID:",self.dish_id)
        print("\nDish Name:",self.dish_id)
        print("\nIngredients:",self.ingredients)
        print("\nInstructions:",self.instructions)
    
class Cookbook:
   def __init__(self):
      self.dishes = []
   def add_dish(self,dish):
         self.dishes.append(dish)
   def show_dishes(self):
      print("\nCookbook Recipies:")
      for dish in self.dishes:
         dish.display()
cb = Cookbook()
dish_id = input("Enter Dish ID:")
name = input("Enter Dish Name:")
ingredients = input("Enter Ingredients:")
instructions= input("Enter Instructions:")
d1 = Dish(dish_id, name, ingredients,instructions)
cb.add_dish(d1)
cb.show_dishes()


      
