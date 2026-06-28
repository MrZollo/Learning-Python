import tkinter as tk
import os
import sys
from tkinter import *
from tkinter import messagebox, filedialog
from tkinter import ttk

def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
    return os.path.join(base_path, relative_path)

class RecipeManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Recipe Manager")
        
        window_width = 560
        window_height = 600
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x_coord = int((screen_width / 2) - (window_width / 2))
        y_coord = int((screen_height / 2) - (window_height / 2))
        self.root.geometry(f"{window_width}x{window_height}+{x_coord}+{y_coord}")
        
        self.recipes = []
        self.file_path = "recipes.txt"
        
        self.create_widgets()
        self.load_recipes()
    
    def create_widgets(self):
        main_frame = Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=BOTH, expand=True)
        
        title_label = Label(main_frame, text="Recipe Manager", font=("Arial", 20, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        Label(main_frame, text="Recipe Name:").grid(row=1, column=0, sticky=W, pady=5)
        self.recipe_name = Entry(main_frame, width=50)
        self.recipe_name.grid(row=1, column=1, sticky=W, pady=5)
        
        Label(main_frame, text="Ingredients:").grid(row=2, column=0, sticky=NW, pady=5)
        ingredients_frame = Frame(main_frame)
        ingredients_frame.grid(row=2, column=1, sticky=W, pady=5)
        self.ingredients = Text(ingredients_frame, width=50, height=5, wrap=WORD)
        ingredients_scroll = Scrollbar(ingredients_frame, command=self.ingredients.yview)
        self.ingredients.config(yscrollcommand=ingredients_scroll.set)
        self.ingredients.pack(side=LEFT, fill=BOTH, expand=True)
        ingredients_scroll.pack(side=RIGHT, fill=Y)

        Label(main_frame, text="Steps:").grid(row=3, column=0, sticky=NW, pady=5)
        steps_frame = Frame(main_frame)
        steps_frame.grid(row=3, column=1, sticky=W, pady=5)
        self.steps = Text(steps_frame, width=50, height=10, wrap=WORD)
        steps_scroll = Scrollbar(steps_frame, command=self.steps.yview)
        self.steps.config(yscrollcommand=steps_scroll.set)
        self.steps.pack(side=LEFT, fill=BOTH, expand=True)
        steps_scroll.pack(side=RIGHT, fill=Y)

        buttons_frame = Frame(main_frame)
        buttons_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        Button(buttons_frame, text="Add Recipe", command=self.add_recipe, width=15).grid(row=0, column=0, padx=5)
        Button(buttons_frame, text="View All Recipes", command=self.view_all_recipes, width=15).grid(row=0, column=1, padx=5)
        Button(buttons_frame, text="Search Recipe", command=self.search_recipe, width=15).grid(row=0, column=2, padx=5)
        Button(buttons_frame, text="Delete All Recipes", command=self.delete_all_recipes, width=15).grid(row=1, column=0, padx=5, pady=10)
        Button(buttons_frame, text="Clear Fields", command=self.clear_fields, width=15).grid(row=1, column=1, padx=5, pady=10)
        Button(buttons_frame, text="Exit", command=self.exit_app, width=15).grid(row=1, column=2, padx=5, pady=10)
        Button(main_frame, text="Information", command=self.show_info, width=15).grid(row=5, column=0, columnspan=2, pady=10)
    
    def load_recipes(self):
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, "r") as file:
                    self.recipes = []
                    current_recipe = None
                    current_section = None
                    
                    for line in file:
                        line = line.strip()
                        if line.startswith("Recipe:"):
                            if current_recipe:
                                self.recipes.append(current_recipe)
                            current_recipe = {
                                "name": line[8:].strip(),
                                "ingredients": [],
                                "steps": []
                            }
                            current_section = None
                        elif line == "Ingredients:":
                            current_section = "ingredients"
                        elif line == "Steps:":
                            current_section = "steps"
                        elif line == "---":
                            continue
                        elif line and current_recipe:
                            if current_section == "ingredients":
                                current_recipe["ingredients"].append(line)
                            elif current_section == "steps":
                                current_recipe["steps"].append(line)
                    if current_recipe:
                        self.recipes.append(current_recipe)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load recipes: {str(e)}")
    
    def save_recipes(self):
        try:
            with open(self.file_path, "w") as file:
                for recipe in self.recipes:
                    file.write(f"Recipe: {recipe['name']}\n")
                    file.write("Ingredients:\n")
                    for ingredient in recipe["ingredients"]:
                        file.write(f"{ingredient}\n")
                    file.write("Steps:\n")
                    for step in recipe["steps"]:
                        file.write(f"{step}\n")
                    file.write("---\n")
            messagebox.showinfo("Success", "Recipes saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save recipes: {str(e)}")
    
    def add_recipe(self):
        name = self.recipe_name.get().strip()
        ingredients = self.ingredients.get("1.0", END).strip().split("\n")
        steps = self.steps.get("1.0", END).strip().split("\n")
        
        if not name:
            messagebox.showwarning("Warning", "Please enter a recipe name!")
            return
        ingredients = [ing for ing in ingredients if ing.strip()]
        steps = [step for step in steps if step.strip()]
        if not ingredients:
            messagebox.showwarning("Warning", "Please enter at least one ingredient!")
            return
        if not steps:
            messagebox.showwarning("Warning", "Please enter at least one step!")
            return
        
        self.recipes.append({
            "name": name,
            "ingredients": ingredients,
            "steps": steps
        })
        self.save_recipes()
        self.clear_fields()
        messagebox.showinfo("Success", "Recipe added successfully!")
    
    def view_all_recipes(self):
        if not self.recipes:
            messagebox.showinfo("Info", "No recipes found!")
            return
        view_window = Toplevel(self.root)
        view_window.title("All Recipes")
        view_window.geometry("500x600")
        
        canvas = Canvas(view_window)
        scrollbar = Scrollbar(view_window, orient="vertical", command=canvas.yview)
        scrollable_frame = Frame(canvas)
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        for i, recipe in enumerate(self.recipes, 1):
            recipe_frame = Frame(scrollable_frame, padx=10, pady=10, relief=GROOVE, bd=1)
            recipe_frame.pack(fill=X, padx=5, pady=5)
            Label(recipe_frame, text=f"{i}. {recipe['name']}", font=("Arial", 12, "bold")).pack(anchor=W)
            Label(recipe_frame, text="Ingredients:", font=("Arial", 10, "bold")).pack(anchor=W)
            for ing in recipe["ingredients"]:
                Label(recipe_frame, text=f"- {ing}", anchor=W).pack(anchor=W)
            Label(recipe_frame, text="Steps:", font=("Arial", 10, "bold")).pack(anchor=W)
            for j, step in enumerate(recipe["steps"], 1):
                Label(recipe_frame, text=f"{j}. {step}", anchor=W).pack(anchor=W)
            Button(recipe_frame, text="Delete", command=lambda r=recipe: self.delete_recipe(r, view_window)).pack(anchor=E)
    
    def delete_recipe(self, recipe, window):
        if messagebox.askyesno("Confirm", f"Delete '{recipe['name']}'?"):
            self.recipes.remove(recipe)
            self.save_recipes()
            messagebox.showinfo("Success", "Recipe deleted successfully!")
            window.destroy()
            self.view_all_recipes()
    
    def search_recipe(self):
        if not self.recipes:
            messagebox.showinfo("Info", "No recipes to search!")
            return
        search_window = Toplevel(self.root)
        search_window.title("Search Recipe")
        search_window.geometry("400x200")
        Label(search_window, text="Enter recipe name:").pack(pady=10)
        search_entry = Entry(search_window, width=40)
        search_entry.pack(pady=5)
        Button(search_window, text="Search", command=lambda: self.perform_search(search_entry.get(), search_window)).pack(pady=10)
    
    def perform_search(self, query, window):
        query = query.strip().lower()
        if not query:
            messagebox.showwarning("Warning", "Please enter a search term!")
            return
        found_recipes = []
        for recipe in self.recipes:
            if query in recipe["name"].lower() or any(query in ing.lower() for ing in recipe["ingredients"]):
                found_recipes.append(recipe)
        window.destroy()
        if not found_recipes:
            messagebox.showinfo("Result", "No recipes found.")
            return
        result_window = Toplevel(self.root)
        result_window.title("Search Results")
        result_window.geometry("500x600")
        Label(result_window, text=f"Search Results for '{query}'", font=("Arial", 14, "bold")).pack(pady=10)
        canvas = Canvas(result_window)
        scrollbar = Scrollbar(result_window, orient="vertical", command=canvas.yview)
        scrollable_frame = Frame(canvas)
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        for i, recipe in enumerate(found_recipes, 1):
            recipe_frame = Frame(scrollable_frame, padx=10, pady=10, relief=GROOVE, bd=1)
            recipe_frame.pack(fill=X, padx=5, pady=5)
            Label(recipe_frame, text=f"{i}. {recipe['name']}", font=("Arial", 12, "bold")).pack(anchor=W)
            Label(recipe_frame, text="Ingredients:", font=("Arial", 10, "bold")).pack(anchor=W)
            for ing in recipe["ingredients"]:
                Label(recipe_frame, text=f"- {ing}", anchor=W).pack(anchor=W)
            Label(recipe_frame, text="Steps:", font=("Arial", 10, "bold")).pack(anchor=W)
            for j, step in enumerate(recipe["steps"], 1):
                Label(recipe_frame, text=f"{j}. {step}", anchor=W).pack(anchor=W)
    
    def delete_all_recipes(self):
        if not self.recipes:
            messagebox.showinfo("Info", "No recipes to delete!")
            return
        if messagebox.askyesno("Confirm", "Delete ALL recipes? This cannot be undone."):
            self.recipes = []
            try:
                if os.path.exists(self.file_path):
                    os.remove(self.file_path)
                messagebox.showinfo("Success", "All recipes deleted.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete file: {str(e)}")
    
    def clear_fields(self):
        self.recipe_name.delete(0, END)
        self.ingredients.delete("1.0", END)
        self.steps.delete("1.0", END)
        
    def exit_app(self):
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.destroy()
    
    def show_info(self):
        info_text = """Recipe Manager Application
        --------------------------
        Version: 1.0
        Features:
        - Add, view, and delete recipes
        - Save recipes to a text file
        - Search recipes by name or ingredient
        - Clear fields
        - Show info window
        
        Created by: M3ngK0De
        Class: DDT4 SAD2
        Course: DFP40203 Python Programming
        """
        messagebox.showinfo("Information", info_text)

def main():
    root = Tk()
    app = RecipeManager(root)
    root.mainloop()

if __name__ == "__main__":
    main()
