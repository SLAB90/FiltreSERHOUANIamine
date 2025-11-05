import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageOps, ImageFilter
from functools import partial

# --- Configuration de l'Interface ---
BG_COLOR = "#2e2e2e"       # Gris fonce (arriere-plan principal)
BUTTON_COLOR = "#4a4a4a"   # Gris moyen (boutons)
TEXT_COLOR = "white"       # Blanc
ACCENT_COLOR = "#007acc"   # Bleu (pour l'accentuation)
FONT = ("Arial", 10, "bold")

# --- Variables Globales ---
original_image = None
display_image = None
panel = None 

# --- Fonctions de Traitement d'Image ---

def open_image():
    """Ouvre une boite de dialogue pour selectionner une image et l'affiche."""
    global original_image, display_image, panel
    
    file_path = filedialog.askopenfilename(
        title="Selectionner une image",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
    )
    
    if file_path:
        original_image = Image.open(file_path).convert("RGB") # Convertit en RGB pour la coherence
        
        # Affiche l'image originale
        update_display(original_image)

def update_display(img_to_show):
    """Redimensionne et affiche l'image dans le panneau."""
    global display_image, panel
    
    img_copy = img_to_show.copy()
    
    # Redimensionnement pour l'affichage (taille max 500x500)
    img_copy.thumbnail((500, 500)) 
    
    display_image = ImageTk.PhotoImage(img_copy)
    
    if panel is None:
        panel = tk.Label(root, image=display_image, bg=BG_COLOR)
        panel.image = display_image
        panel.pack(padx=20, pady=20, fill="both", expand=True)
    else:
        panel.configure(image=display_image)
        panel.image = display_image

def apply_filter(filter_name):
    """Applique le filtre selectionne a l'image originale et l'affiche."""
    global original_image
    
    if original_image is None:
        return # Ne fait rien si aucune image n'est chargee

    img_filtered = original_image.copy()

    # --- Logique de Filtrage ---
    if filter_name == "Original":
        img_filtered = original_image # Affiche l'original

    elif filter_name == "Noir et Blanc":
        img_filtered = img_filtered.convert('L') # Luminosite
    
    elif filter_name == "Sepia":
        img_filtered = ImageOps.grayscale(img_filtered) 
        img_filtered = ImageOps.colorize(img_filtered, "#4e3a2b", "#fff0c1") 

    elif filter_name == "Sepia Inverse": 
        img_filtered = ImageOps.grayscale(img_filtered) 
        img_filtered = ImageOps.colorize(img_filtered, "#fff0c1", "#4e3a2b") 
    
    elif filter_name == "Flou (Blur)":
        img_filtered = img_filtered.filter(ImageFilter.GaussianBlur(radius=2)) 
        
    elif filter_name == "Contour":
        img_filtered = img_filtered.filter(ImageFilter.FIND_EDGES)
        
    elif filter_name == "Negatif":
        img_filtered = ImageOps.invert(img_filtered)
        
    elif filter_name == "Detail Accentue": # CORRECTION: Plus d'accent
        img_filtered = img_filtered.filter(ImageFilter.SHARPEN)
    
    # --- Mise a jour de l'Affichage ---
    update_display(img_filtered)
    
# --- Interface Utilisateur (Tkinter) ---

# Fenetre principale
root = tk.Tk()
root.title("Filtres Photo Python (GitHub Project)")
root.geometry("800x650") 
root.configure(bg=BG_COLOR)

# Cadre pour les boutons du haut (Ouvrir / Sauvegarder)
top_frame = tk.Frame(root, bg=BG_COLOR)
top_frame.pack(fill="x", pady=10, padx=20)

# Bouton pour ouvrir le fichier
open_button = tk.Button(
    top_frame, 
    text="Ouvrir une image", 
    command=open_image,
    bg=ACCENT_COLOR, 
    fg=TEXT_COLOR, 
    font=FONT,
    relief=tk.FLAT
)
open_button.pack(side=tk.LEFT, padx=10, pady=5)

# Cadre pour les boutons de filtre
filter_frame = tk.Frame(root, bg=BG_COLOR)
filter_frame.pack(fill="x", pady=10, padx=20)

# Boutons pour les filtres
filters = [
    "Original", "Noir et Blanc", "Sepia", "Sepia Inverse", 
    "Flou (Blur)", "Contour", "Negatif", "Detail Accentue" # CORRECTION
]

row_counter = 0
col_counter = 0
MAX_COLS = 4

for f in filters:
    button = tk.Button(
        filter_frame, 
        text=f, 
        command=partial(apply_filter, f), 
        bg=BUTTON_COLOR, 
        fg=TEXT_COLOR, 
        font=FONT,
        relief=tk.FLAT, 
        width=15
    )
    # Disposition en grille de 4 colonnes
    button.grid(row=row_counter, column=col_counter, padx=5, pady=5, sticky="ew")
    
    col_counter += 1
    if col_counter >= MAX_COLS:
        col_counter = 0
        row_counter += 1

# Boucle principale de l'application
root.mainloop()