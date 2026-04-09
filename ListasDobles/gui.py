"""
GUI module for circular doubly linked list Pokémon navigator.

This module implements a vibrant, modern desktop GUI with explicit pointer-based navigation
visualization, showing the circular doubly linked list structure in action.
"""

import customtkinter as ctk
from PIL import Image, ImageTk
from pathlib import Path


# Color scheme by Pokémon type
TYPE_COLORS = {
    "Fire": ("#FF6B6B", "#FFE0E0"),
    "Water": ("#4A90E2", "#E0E8FF"),
    "Grass": "#51CF66",
    "Electric": "#FFD93D",
    "Psychic": "#C77DFF",
    "Fighting": "#E56B6F",
    "Normal": "#C0C0C0",
    "Poison": "#B19CD9",
    "Fairy": "#FFB6E1",
}


def get_type_color(pokemon_type: str) -> tuple:
    """
    Get primary and secondary colors for a Pokémon type.
    
    Args:
        pokemon_type (str): Type of the Pokémon
    
    Returns:
        tuple: (primary_color, secondary_color)
    """
    # Extract primary type
    primary_type = pokemon_type.split("/")[0].strip()
    
    if primary_type in TYPE_COLORS:
        color = TYPE_COLORS[primary_type]
        if isinstance(color, tuple):
            return color
        else:
            return (color, color)
    return ("#808080", "#E0E0E0")


def get_stat_description(value: int) -> str:
    """Get descriptive text for a stat value."""
    if value < 30:
        return "Very Low"
    elif value < 50:
        return "Low"
    elif value < 80:
        return "Medium"
    elif value < 110:
        return "High"
    else:
        return "Very High"


def get_stat_color(value: int) -> str:
    """Get color based on stat value."""
    if value < 50:
        return "#E74C3C"  # Red
    elif value < 80:
        return "#F39C12"  # Orange
    elif value < 110:
        return "#2ECC71"  # Green
    else:
        return "#3498DB"  # Blue


class StatDisplay(ctk.CTkFrame):
    """
    Display a single stat with description and visual bar.
    
    Attributes:
        stat_name (str): Name of the stat
        stat_value (int): Value of the stat
        description (str): Descriptive text
    """
    
    def __init__(self, parent, stat_name: str, stat_value: int, description: str, color: str, **kwargs):
        """
        Initialize stat display.
        
        Args:
            parent: Parent widget
            stat_name (str): Name (e.g., "HP", "ATK")
            stat_value (int): Value (0-150)
            description (str): Description (e.g., "Low", "High")
            color (str): Color for the bar
            **kwargs: Additional CTkFrame arguments
        """
        super().__init__(parent, fg_color="transparent", **kwargs)
        
        # Header with name and value
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", pady=(5, 2))
        
        name_label = ctk.CTkLabel(
            header,
            text=stat_name,
            font=("Helvetica", 12, "bold"),
            text_color="#FFD700"
        )
        name_label.pack(side="left")
        
        value_label = ctk.CTkLabel(
            header,
            text=f"{stat_value}",
            font=("Helvetica", 11, "bold"),
            text_color=color
        )
        value_label.pack(side="right", padx=(10, 0))
        
        # Description
        desc_label = ctk.CTkLabel(
            header,
            text=description,
            font=("Helvetica", 10),
            text_color="#AAAAAA"
        )
        desc_label.pack(side="right", padx=(5, 10))
        
        # Progress bar background
        bar_bg = ctk.CTkFrame(
            self,
            fg_color="#333333",
            height=8,
            corner_radius=4
        )
        bar_bg.pack(fill="x", pady=3)
        bar_bg.pack_propagate(False)
        
        # Progress bar fill
        normalized = min(stat_value / 150, 1.0)
        bar_fill = ctk.CTkFrame(
            bar_bg,
            fg_color=color,
            height=8,
            corner_radius=4
        )
        bar_fill.pack(side="left", fill="y")
        bar_fill.configure(width=int(normalized * 280))


class PointerCard(ctk.CTkFrame):
    """
    Shows the linked list pointer traversal: Previous ← Current → Next.
    
    This visualizes the circular doubly linked list structure in real-time.
    """
    
    def __init__(self, parent, current_pokemon: dict, prev_pokemon: dict, next_pokemon: dict, **kwargs):
        """
        Initialize pointer card showing structure navigation.
        
        Args:
            parent: Parent widget
            current_pokemon (dict): Current node data
            prev_pokemon (dict): Previous node data (via pointer.prev)
            next_pokemon (dict): Next node data (via pointer.next)
            **kwargs: Additional CTkFrame arguments
        """
        super().__init__(parent, fg_color="#1a1a1a", corner_radius=10, **kwargs)
        
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=15, pady=10)
        
        # Title
        title = ctk.CTkLabel(
            container,
            text="🔗 Pointer Navigation (Circular Doubly Linked List)",
            font=("Helvetica", 11, "bold"),
            text_color="#00FF00"
        )
        title.pack(pady=(0, 10))
        
        # Pointer visualization
        pointer_frame = ctk.CTkFrame(container, fg_color="transparent")
        pointer_frame.pack(fill="x")
        
        # Previous
        prev_box = ctk.CTkFrame(
            pointer_frame,
            fg_color="#222222",
            corner_radius=8,
            border_width=2,
            border_color="#FF6B6B"
        )
        prev_box.pack(side="left", padx=5, fill="both", expand=True)
        
        prev_label = ctk.CTkLabel(
            prev_box,
            text="← PREV\n(pointer.prev)",
            font=("Helvetica", 9, "bold"),
            text_color="#FF6B6B"
        )
        prev_label.pack(pady=8)
        
        prev_name = ctk.CTkLabel(
            prev_box,
            text=prev_pokemon['name'],
            font=("Helvetica", 10, "bold"),
            text_color="#FFFFFF"
        )
        prev_name.pack(pady=5)
        
        # Arrow
        arrow = ctk.CTkLabel(
            pointer_frame,
            text="←→",
            font=("Helvetica", 16, "bold"),
            text_color="#00FF00"
        )
        arrow.pack(side="left", padx=10)
        
        # Current
        curr_box = ctk.CTkFrame(
            pointer_frame,
            fg_color="#222222",
            corner_radius=8,
            border_width=2,
            border_color="#00FF00"
        )
        curr_box.pack(side="left", padx=5, fill="both", expand=True)
        
        curr_label = ctk.CTkLabel(
            curr_box,
            text="⭐ CURRENT",
            font=("Helvetica", 9, "bold"),
            text_color="#00FF00"
        )
        curr_label.pack(pady=8)
        
        curr_name = ctk.CTkLabel(
            curr_box,
            text=current_pokemon['name'],
            font=("Helvetica", 11, "bold"),
            text_color="#FFFFFF"
        )
        curr_name.pack(pady=5)
        
        # Arrow
        arrow2 = ctk.CTkLabel(
            pointer_frame,
            text="←→",
            font=("Helvetica", 16, "bold"),
            text_color="#00FF00"
        )
        arrow2.pack(side="left", padx=10)
        
        # Next
        next_box = ctk.CTkFrame(
            pointer_frame,
            fg_color="#222222",
            corner_radius=8,
            border_width=2,
            border_color="#FF6B6B"
        )
        next_box.pack(side="left", padx=5, fill="both", expand=True)
        
        next_label = ctk.CTkLabel(
            next_box,
            text="NEXT →\n(pointer.next)",
            font=("Helvetica", 9, "bold"),
            text_color="#FF6B6B"
        )
        next_label.pack(pady=8)
        
        next_name = ctk.CTkLabel(
            next_box,
            text=next_pokemon['name'],
            font=("Helvetica", 10, "bold"),
            text_color="#FFFFFF"
        )
        next_name.pack(pady=5)


class StatBar(ctk.CTkFrame):
    """
    Represents a single stat bar with label and progress visualization.
    
    Attributes:
        stat_name (str): Name of the statistic
        stat_value (int): Value of the statistic (0-255)
    """
    
    def __init__(self, parent, stat_name: str, stat_value: int, **kwargs):
        """
        Initialize a stat bar.
        
        Args:
            parent: Parent widget
            stat_name (str): Name of the stat (HP, Attack, etc.)
            stat_value (int): Value of the stat
            **kwargs: Additional keyword arguments for CTkFrame
        """
        super().__init__(parent, fg_color="transparent", **kwargs)
        
        # Main container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="x", pady=3)
        
        # Stat label with value
        label_frame = ctk.CTkFrame(container, fg_color="transparent")
        label_frame.pack(fill="x")
        
        stat_label = ctk.CTkLabel(
            label_frame,
            text=stat_name,
            font=("Helvetica", 11, "bold"),
            text_color=("#333333", "#cccccc"),
            anchor="w"
        )
        stat_label.pack(side="left", padx=5)
        
        value_label = ctk.CTkLabel(
            label_frame,
            text=f"{stat_value}",
            font=("Helvetica", 10),
            text_color=("#666666", "#aaaaaa")
        )
        value_label.pack(side="right", padx=5)
        
        # Progress bar background
        bar_bg = ctk.CTkFrame(
            container,
            fg_color=("#e0e0e0", "#333333"),
            height=8,
            corner_radius=4
        )
        bar_bg.pack(fill="x", padx=5, pady=2)
        bar_bg.pack_propagate(False)
        
        # Progress bar fill
        bar_color = self._get_stat_color(stat_value)
        bar_fill = ctk.CTkFrame(
            bar_bg,
            fg_color=bar_color,
            height=8,
            corner_radius=4
        )
        bar_fill.pack(side="left", fill="y", padx=0)
        
        # Set width based on percentage
        self.after(10, lambda: bar_fill.configure(width=int((min(stat_value / 150, 1.0)) * 250)))
    
    def _get_stat_color(self, value: int) -> str:
        """
        Get color based on stat value.
        
        Args:
            value (int): Stat value
        
        Returns:
            str: Color code
        """
        if value < 50:
            return "#E67E74"  # Red
        elif value < 100:
            return "#F5A623"  # Orange
        elif value < 130:
            return "#7ED321"  # Green
        else:
            return "#4A90E2"  # Blue


class PokemonCard(ctk.CTkFrame):
    """
    Main Pokémon card with image, info, and statistics.
    
    Shows:
    - Circular Doubly Linked List pointer navigation visualization
    - Pokémon image
    - Name, ID, and type
    - All 6 stats with descriptions and colored bars
    """
    
    def __init__(self, parent, pokemon_data: dict, prev_data: dict, next_data: dict, **kwargs):
        """
        Initialize Pokémon card.
        
        Args:
            parent: Parent widget
            pokemon_data (dict): Current Pokémon data
            prev_data (dict): Previous Pokémon data
            next_data (dict): Next Pokémon data
            **kwargs: Additional CTkFrame arguments
        """
        super().__init__(parent, **kwargs)
        self.pokemon_data = pokemon_data
        self.prev_data = prev_data
        self.next_data = next_data
        
        # Get type color
        primary_color, _ = get_type_color(pokemon_data['type'])
        
        self.configure(
            fg_color="#0F0F0F",
            corner_radius=20,
            border_width=3,
            border_color=primary_color
        )
        
        # Main container
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=20, pady=20)
        
        # === POINTER CARD (Shows list structure) ===
        pointer_card = PointerCard(main, pokemon_data, prev_data, next_data)
        pointer_card.pack(fill="x", pady=(0, 15))
        
        # === TOP: Image with type color ===
        img_frame = ctk.CTkFrame(
            main,
            fg_color=primary_color,
            corner_radius=15,
            height=280
        )
        img_frame.pack(fill="both", expand=True, pady=(0, 15))
        img_frame.pack_propagate(False)
        
        self._load_image(img_frame)
        
        # === MIDDLE: Name and Type ===
        info_section = ctk.CTkFrame(main, fg_color="transparent")
        info_section.pack(fill="x", pady=(0, 15))
        
        # Name in gold
        name = ctk.CTkLabel(
            info_section,
            text=pokemon_data['name'].upper(),
            font=("Helvetica", 28, "bold"),
            text_color="#FFD700"
        )
        name.pack(anchor="w")
        
        # Type and ID
        type_id = ctk.CTkLabel(
            info_section,
            text=f"#{pokemon_data['id']:03d} • {pokemon_data['type']}",
            font=("Helvetica", 12),
            text_color=primary_color
        )
        type_id.pack(anchor="w", pady=(3, 0))
        
        # === BOTTOM: Stats Grid ===
        stats_title = ctk.CTkLabel(
            main,
            text="⚡ BATTLE STATS",
            font=("Helvetica", 13, "bold"),
            text_color="#00FF00"
        )
        stats_title.pack(anchor="w", pady=(10, 10))
        
        stats = pokemon_data.get('stats', {})
        
        # Create stat entries with descriptions
        stat_entries = [
            ("HP", stats.get('hp', 0)),
            ("ATK", stats.get('attack', 0)),
            ("DEF", stats.get('defense', 0)),
            ("SP.ATK", stats.get('sp_atk', 0)),
            ("SP.DEF", stats.get('sp_def', 0)),
            ("SPD", stats.get('speed', 0))
        ]
        
        for stat_name, stat_val in stat_entries:
            col = ctk.CTkFrame(main, fg_color="transparent")
            col.pack(fill="x", pady=5)
            StatDisplay(col, stat_name, stat_val, get_stat_description(stat_val), get_stat_color(stat_val))
    
    def _load_image(self, parent):
        """Load and display Pokémon image."""
        try:
            image_path = Path(self.pokemon_data['image_path'])
            if image_path.exists():
                img = Image.open(image_path).convert('RGBA')
                img.thumbnail((250, 250), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                
                label = ctk.CTkLabel(parent, image=photo, text="", fg_color="transparent")
                label.image = photo
                label.pack(pady=10, padx=10)
                return
        except Exception as e:
            print(f"Image error: {e}")
        
        # Placeholder
        placeholder = ctk.CTkLabel(
            parent,
            text="🖼️ No Image",
            font=("Helvetica", 20),
            text_color="#666666"
        )
        placeholder.pack(expand=True)
    
    def update_pokemon(self, pokemon_data: dict, prev_data: dict, next_data: dict):
        """Update card with new Pokémon."""
        self.pokemon_data = pokemon_data
        self.prev_data = prev_data
        self.next_data = next_data
        
        # Clear and rebuild
        for widget in self.winfo_children():
            widget.destroy()
        
        primary_color, _ = get_type_color(pokemon_data['type'])
        
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Pointer card
        pointer_card = PointerCard(main, pokemon_data, prev_data, next_data)
        pointer_card.pack(fill="x", pady=(0, 15))
        
        # Image
        img_frame = ctk.CTkFrame(main, fg_color=primary_color, corner_radius=15, height=280)
        img_frame.pack(fill="both", expand=True, pady=(0, 15))
        img_frame.pack_propagate(False)
        self._load_image(img_frame)
        
        # Info
        info = ctk.CTkFrame(main, fg_color="transparent")
        info.pack(fill="x", pady=(0, 15))
        
        name = ctk.CTkLabel(info, text=pokemon_data['name'].upper(), font=("Helvetica", 28, "bold"), text_color="#FFD700")
        name.pack(anchor="w")
        
        type_id = ctk.CTkLabel(info, text=f"#{pokemon_data['id']:03d} • {pokemon_data['type']}", font=("Helvetica", 12), text_color=primary_color)
        type_id.pack(anchor="w", pady=(3, 0))
        
        # Stats
        stats_title = ctk.CTkLabel(main, text="⚡ BATTLE STATS", font=("Helvetica", 13, "bold"), text_color="#00FF00")
        stats_title.pack(anchor="w", pady=(10, 10))
        
        stats = pokemon_data.get('stats', {})
        for stat_name, key in [("HP", "hp"), ("ATK", "attack"), ("DEF", "defense"), 
                              ("SP.ATK", "sp_atk"), ("SP.DEF", "sp_def"), ("SPD", "speed")]:
            val = stats.get(key, 0)
            col = ctk.CTkFrame(main, fg_color="transparent")
            col.pack(fill="x", pady=5)
            StatDisplay(col, stat_name, val, get_stat_description(val), get_stat_color(val))


class NavigationButton(ctk.CTkButton):
    """Vibrant navigation button."""
    
    def __init__(self, parent, text: str, **kwargs):
        super().__init__(parent, text=text, **kwargs)
        self.configure(
            font=("Helvetica", 14, "bold"),
            height=50,
            corner_radius=12,
            border_width=2,
            fg_color="#1a1a1a",
            text_color="#FFFFFF",
            hover_color="#2a2a2a"
        )


class StatusBar(ctk.CTkFrame):
    """
    Represents a Pokémon card widget displaying image, stats, and information.
    
    This frame displays:
    - Pokémon image with rounded corners
    - Name and type information
    - Detailed statistics with visual bars
    - ID information
    
    Attributes:
        pokemon_data (dict): Dictionary containing Pokémon information
        image_label (ctk.CTkLabel): Label for displaying Pokémon image
    """
    
    def __init__(self, parent, pokemon_data: dict, **kwargs):
        """
        Initialize the Pokémon card.
        
        Args:
            parent: Parent widget
            pokemon_data (dict): Dictionary with keys: id, name, type, image_path, stats
            **kwargs: Additional keyword arguments for CTkFrame
        """
        super().__init__(parent, **kwargs)
        self.pokemon_data = pokemon_data
        self.image_label = None
        self.image_frame = None
        self.name_label = None
        self.info_label = None
        self.stats_frame = None
        self._create_widgets()
    
    def _create_widgets(self):
        """Create and arrange all widgets for the card."""
        # Configure frame appearance
        self.configure(
            fg_color=("#f5f5f5", "#1e1e1e"),
            corner_radius=20,
            border_width=2,
            border_color=("#d0d0d0", "#404040")
        )
        
        # Vertical scroll frame for better organization
        scroll_frame = ctk.CTkFrame(self, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, pady=15, padx=15)
        
        # === TOP SECTION: Image ===
        image_frame_container = ctk.CTkFrame(
            scroll_frame,
            fg_color=("#e8e8e8", "#2a2a2a"),
            corner_radius=15
        )
        image_frame_container.pack(pady=10, fill="both", expand=True)
        
        self.image_frame = image_frame_container
        self._load_and_display_image(self.image_frame)
        
        # === MIDDLE SECTION: Name and Type ===
        header_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        header_frame.pack(pady=10, fill="x")
        
        self.name_label = ctk.CTkLabel(
            header_frame,
            text=self.pokemon_data['name'],
            font=("Helvetica", 26, "bold"),
            text_color=("#1a1a1a", "#e5e5e5")
        )
        self.name_label.pack(anchor="w")
        
        type_and_id = f"#{self.pokemon_data['id']:03d} | {self.pokemon_data['type']}"
        self.info_label = ctk.CTkLabel(
            header_frame,
            text=type_and_id,
            font=("Helvetica", 11),
            text_color=("#666666", "#999999")
        )
        self.info_label.pack(anchor="w", pady=2)
        
        # === BOTTOM SECTION: Stats ===
        stats_title = ctk.CTkLabel(
            scroll_frame,
            text="Stats",
            font=("Helvetica", 14, "bold"),
            text_color=("#1a1a1a", "#e5e5e5")
        )
        stats_title.pack(anchor="w", pady=(15, 5))
        
        self.stats_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        self.stats_frame.pack(fill="x", pady=5)
        
        self._create_stat_bars()
    
    def _create_stat_bars(self):
        """Create and display stat bars for the Pokémon."""
        if "stats" not in self.pokemon_data:
            return
        
        stats = self.pokemon_data["stats"]
        stat_order = [
            ("HP", stats.get("hp", 0)),
            ("ATK", stats.get("attack", 0)),
            ("DEF", stats.get("defense", 0)),
            ("SP.ATK", stats.get("sp_atk", 0)),
            ("SP.DEF", stats.get("sp_def", 0)),
            ("SPD", stats.get("speed", 0))
        ]
        
        for stat_name, stat_value in stat_order:
            StatBar(self.stats_frame, stat_name, stat_value)
    
    def _load_and_display_image(self, parent):
        """
        Load and display the Pokémon image with rounded corners.
        
        Args:
            parent: Parent widget to place the image in
        """
        try:
            image_path = Path(self.pokemon_data['image_path'])
            if image_path.exists():
                # Load image
                pil_image = Image.open(image_path).convert('RGBA')
                
                # Resize to fit card
                pil_image.thumbnail((280, 280), Image.Resampling.LANCZOS)
                
                # Create rounded corners
                pil_image = self._create_rounded_image(pil_image)
                
                # Convert to PhotoImage
                photo = ImageTk.PhotoImage(pil_image)
                
                self.image_label = ctk.CTkLabel(
                    parent,
                    image=photo,
                    text="",
                    fg_color="transparent"
                )
                self.image_label.image = photo
                self.image_label.pack(pady=15, padx=15, fill="both", expand=True)
            else:
                self._display_placeholder(parent)
        except Exception as e:
            print(f"Error loading image: {e}")
            self._display_placeholder(parent)
    
    def _create_rounded_image(self, image, radius=15):
        """
        Create rounded corners for an image.
        
        Args:
            image (PIL.Image): The image to apply rounded corners to
            radius (int): Radius of the rounded corners
        
        Returns:
            PIL.Image: Image with rounded corners
        """
        # Create a mask for rounded corners
        size = image.size
        mask = Image.new('L', size, 0)
        mask_draw = __import__('PIL.ImageDraw', fromlist=['ImageDraw']).Draw(mask)
        mask_draw.rounded_rectangle((0, 0) + size, radius=radius, fill=255)
        
        # Apply mask
        image.putalpha(mask)
        return image
    
    def _display_placeholder(self, parent):
        """Display a placeholder when image is not available."""
        placeholder = ctk.CTkLabel(
            parent,
            text="Image not available",
            font=("Helvetica", 14),
            text_color=("#444444", "#888888")
        )
        placeholder.pack(pady=50, padx=20, fill="both", expand=True)
    
    def update_pokemon(self, pokemon_data: dict):
        """
        Update the card with new Pokémon data.
        
        Args:
            pokemon_data (dict): New Pokémon information
        """
        self.pokemon_data = pokemon_data
        
        # Update name label
        if self.name_label:
            self.name_label.configure(text=pokemon_data['name'])
        
        # Update info label
        if self.info_label:
            type_and_id = f"#{pokemon_data['id']:03d} | {pokemon_data['type']}"
            self.info_label.configure(text=type_and_id)
        
        # Update stats bars
        if self.stats_frame:
            for widget in self.stats_frame.winfo_children():
                widget.destroy()
            self._create_stat_bars()
        
        # Update image
        if self.image_frame:
            # Clear image frame
            for widget in self.image_frame.winfo_children():
                widget.destroy()
            
            # Reload image in the frame
            self._load_and_display_image(self.image_frame)


class StatusBar(ctk.CTkFrame):
    """
    Status bar displaying current position in the list.
    """
    
    def __init__(self, parent, **kwargs):
        """Initialize the status bar."""
        super().__init__(
            parent,
            fg_color="#1a1a1a",
            corner_radius=10,
            height=50,
            **kwargs
        )
        self.pack_propagate(False)
        
        self.position_label = ctk.CTkLabel(
            self,
            text="",
            font=("Helvetica", 11, "bold"),
            text_color="#00FF00"
        )
        self.position_label.pack(pady=12, padx=15)
    
    def update_position(self, current: int, total: int):
        """Update the position display."""
        percentage = int((current / total) * 100) if total > 0 else 0
        text = f"📍 POSITION: {current}/{total} ({percentage}%) | 🔄 CIRCULAR STRUCTURE | 🔗 DOUBLE LINKED TRAVERSAL"
        self.position_label.configure(text=text)


class ManagementPanel(ctk.CTkToplevel):
    """
    Management panel for adding/removing Pokémon from the circular list.
    
    Implements ADT operations:
    - insert_at_end(): Add a new Pokémon to the list
    - delete_by_value(): Remove a Pokémon by ID
    
    Provides UI for dynamic list manipulation and visual feedback.
    """
    
    def __init__(self, pokemon_list, on_update_callback):
        """
        Initialize the management panel.
        
        Args:
            pokemon_list (CircularDoublyLinkedList): Reference to the main list
            on_update_callback (callable): Callback function when list is modified
        """
        super().__init__()
        self.pokemon_list = pokemon_list
        self.on_update_callback = on_update_callback
        
        # Configure window
        self.title("📋 MANAGEMENT PANEL - List Operations")
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Center on parent
        self._center_window()
        
        # Create UI
        self._create_ui()
    
    def _center_window(self):
        """Center dialog relative to parent."""
        self.update_idletasks()
        w = self.winfo_width()
        h = self.winfo_height()
        x = self.winfo_screenwidth() // 2 - w // 2
        y = self.winfo_screenheight() // 2 - h // 2
        self.geometry(f"{w}x{h}+{x}+{y}")
    
    def _create_ui(self):
        """Create management panel UI."""
        main = ctk.CTkFrame(self, fg_color="#0a0a0a")
        main.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Title
        title = ctk.CTkLabel(
            main,
            text="📋 List Management",
            font=("Helvetica", 20, "bold"),
            text_color="#FF00FF"
        )
        title.pack(pady=(0, 20))
        
        # === ADD POKÉMON SECTION ===
        add_section = ctk.CTkFrame(main, fg_color="#1a1a1a", corner_radius=10)
        add_section.pack(fill="x", pady=10)
        
        add_title = ctk.CTkLabel(
            add_section,
            text="➕ Add Pokémon (insert_at_end)",
            font=("Helvetica", 12, "bold"),
            text_color="#00FF00"
        )
        add_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        # ID input
        id_frame = ctk.CTkFrame(add_section, fg_color="transparent")
        id_frame.pack(fill="x", padx=15, pady=5)
        
        id_label = ctk.CTkLabel(id_frame, text="Pokémon ID:", font=("Helvetica", 10))
        id_label.pack(side="left")
        
        self.id_entry = ctk.CTkEntry(id_frame, placeholder_text="e.g., 1, 4, 7...")
        self.id_entry.pack(side="right", fill="x", expand=True, padx=(10, 0))
        
        # List of available IDs
        info_label = ctk.CTkLabel(
            add_section,
            text="Available IDs: 1, 4, 7, 25, 39, 54, 63, 66\n(From initial data set)",
            font=("Helvetica", 9),
            text_color="#999999",
            justify="left"
        )
        info_label.pack(anchor="w", padx=15, pady=5)
        
        add_btn = ctk.CTkButton(
            add_section,
            text="ADD Pokémon",
            command=self._add_pokemon,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            font=("Helvetica", 11, "bold")
        )
        add_btn.pack(fill="x", padx=15, pady=(5, 10))
        
        # === DELETE POKÉMON SECTION ===
        del_section = ctk.CTkFrame(main, fg_color="#1a1a1a", corner_radius=10)
        del_section.pack(fill="x", pady=10)
        
        del_title = ctk.CTkLabel(
            del_section,
            text="❌ Delete Pokémon (delete_by_value)",
            font=("Helvetica", 12, "bold"),
            text_color="#FF6B6B"
        )
        del_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        # Delete ID input
        del_id_frame = ctk.CTkFrame(del_section, fg_color="transparent")
        del_id_frame.pack(fill="x", padx=15, pady=5)
        
        del_id_label = ctk.CTkLabel(del_id_frame, text="Pokémon ID:", font=("Helvetica", 10))
        del_id_label.pack(side="left")
        
        self.del_id_entry = ctk.CTkEntry(del_id_frame, placeholder_text="Enter ID to delete...")
        self.del_id_entry.pack(side="right", fill="x", expand=True, padx=(10, 0))
        
        del_btn = ctk.CTkButton(
            del_section,
            text="DELETE Pokémon",
            command=self._delete_pokemon,
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Helvetica", 11, "bold")
        )
        del_btn.pack(fill="x", padx=15, pady=(5, 10))
        
        # === LIST INFO SECTION ===
        info_section = ctk.CTkFrame(main, fg_color="#1a1a1a", corner_radius=10)
        info_section.pack(fill="x", pady=10)
        
        info_title = ctk.CTkLabel(
            info_section,
            text="ℹ️ List Information",
            font=("Helvetica", 12, "bold"),
            text_color="#00FF00"
        )
        info_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.info_label = ctk.CTkLabel(
            info_section,
            text="",
            font=("Helvetica", 10),
            text_color="#CCCCCC",
            justify="left"
        )
        self.info_label.pack(anchor="w", padx=15, pady=(5, 10))
        
        self._update_info()
        
        # === MESSAGE SECTION ===
        self.message_label = ctk.CTkLabel(
            main,
            text="",
            font=("Helvetica", 10),
            text_color="#FFD700"
        )
        self.message_label.pack(pady=10)
        
        # Close button
        close_btn = ctk.CTkButton(
            main,
            text="Close",
            command=self.destroy,
            fg_color="#555555",
            hover_color="#666666"
        )
        close_btn.pack(fill="x", pady=(10, 0))
    
    def _add_pokemon(self):
        """Add a new Pokémon to the list using insert_at_end operation."""
        try:
            pokemon_id = int(self.id_entry.get())
            
            # Create new Pokémon data
            new_pokemon = {
                "id": pokemon_id,
                "name": f"Pokémon #{pokemon_id}",
                "type": "Normal",
                "image_path": "",
                "stats": {
                    "hp": 50, "attack": 50, "defense": 50,
                    "sp_atk": 50, "sp_def": 50, "speed": 50
                }
            }
            
            # Insert at end (TDA operation)
            self.pokemon_list.insert_at_end(new_pokemon)
            
            self._show_message(f"✓ Added Pokémon #{pokemon_id}", "#2ECC71")
            self.id_entry.delete(0, "end")
            self._update_info()
            self.on_update_callback()
        except ValueError:
            self._show_message("❌ Invalid ID. Enter a number.", "#E74C3C")
    
    def _delete_pokemon(self):
        """Delete a Pokémon from the list using delete_by_value operation."""
        try:
            pokemon_id = int(self.del_id_entry.get())
            
            # Delete by value (TDA operation)
            deleted = self.pokemon_list.delete_by_value(pokemon_id)
            
            if deleted:
                self._show_message(f"✓ Deleted Pokémon #{pokemon_id}", "#2ECC71")
                self.del_id_entry.delete(0, "end")
                self._update_info()
                self.on_update_callback()
            else:
                self._show_message(f"❌ Pokémon #{pokemon_id} not found", "#E74C3C")
        except ValueError:
            self._show_message("❌ Invalid ID. Enter a number.", "#E74C3C")
    
    def _update_info(self):
        """Update list information display."""
        size = self.pokemon_list.get_size()
        head_name = self.pokemon_list.get_head().data['name'] if self.pokemon_list.get_head() else "N/A"
        
        info_text = f"Total Pokémon: {size}\nHead: {head_name}\nStructure: Circular"
        self.info_label.configure(text=info_text)
    
    def _show_message(self, message: str, color: str):
        """Display a temporary message."""
        self.message_label.configure(text=message, text_color=color)
        self.after(2000, lambda: self.message_label.configure(text=""))


class PokemonNavigatorApp(ctk.CTk):
    """
    Main application window for Pokémon circular list navigator.
    
    This application shows explicit pointer-based navigation through a circular doubly linked list.
    Includes management panel for dynamic list operations (insert, delete).
    """
    
    def __init__(self, pokemon_list, **kwargs):
        """
        Initialize the main application window.
        
        Args:
            pokemon_list (CircularDoublyLinkedList): Initialized list with Pokémon
            **kwargs: Additional keyword arguments for CTk
        """
        super().__init__(**kwargs)
        
        # Set appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Store data structure
        self.pokemon_list = pokemon_list
        self.current_node = pokemon_list.get_head()
        
        # Configure window
        self.title("⚡ POKÉMON NAVIGATOR - Circular Doubly Linked List ⚡")
        self.geometry("950x1150")
        self.minsize(850, 950)
        
        # Center window on screen
        self._center_window()
        
        # Create UI
        self._create_ui()
        
        # Update display
        self._update_display()
    
    def _center_window(self):
        """Center the window on the screen."""
        self.update_idletasks()
        w = self.winfo_width()
        h = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2) - 50
        self.geometry(f"{w}x{h}+{x}+{y}")
    
    def _create_ui(self):
        """Create vibrant UI with management panel access."""
        main = ctk.CTkFrame(self, fg_color="#0a0a0a")
        main.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Header
        header = ctk.CTkFrame(main, fg_color="transparent")
        header.pack(fill="x", pady=(0, 20))
        
        title = ctk.CTkLabel(
            header,
            text="⚡ POKÉMON EXPLORER ⚡",
            font=("Helvetica", 32, "bold"),
            text_color="#FF00FF"
        )
        title.pack(side="left", padx=10)
        
        subtitle = ctk.CTkLabel(
            header,
            text="Circular Doubly Linked List | Pointer Navigation",
            font=("Helvetica", 11),
            text_color="#00FF00"
        )
        subtitle.pack(side="left", padx=20)
        
        # Management button
        mgmt_btn = ctk.CTkButton(
            header,
            text="📋 Management",
            command=self._open_management_panel,
            fg_color="#FF6B6B",
            hover_color="#FF5252",
            width=120,
            height=35,
            font=("Helvetica", 10, "bold")
        )
        mgmt_btn.pack(side="right", padx=10)
        
        # Card
        card_container = ctk.CTkFrame(main, fg_color="transparent")
        card_container.pack(fill="both", expand=True, pady=(0, 20))
        
        self.card = PokemonCard(
            card_container,
            self.current_node.data,
            self.current_node.prev.data,
            self.current_node.next.data
        )
        self.card.pack(fill="both", expand=True)
        
        # Navigation
        nav = ctk.CTkFrame(main, fg_color="transparent")
        nav.pack(fill="x", pady=20)
        
        prev_btn = NavigationButton(
            nav,
            text="◀ PREVIOUS (pointer.prev)",
            command=self._prev,
        )
        prev_btn.pack(side="left", padx=8, fill="both", expand=True)
        prev_btn.configure(border_color="#FF6B6B")
        
        next_btn = NavigationButton(
            nav,
            text="NEXT (pointer.next) ▶",
            command=self._next,
        )
        next_btn.pack(side="right", padx=8, fill="both", expand=True)
        next_btn.configure(border_color="#00FF00")
        
        # Status
        self.status_frame = StatusBar(main)
        self.status_frame.pack(fill="x")
        
        # Keyboard
        self.bind("<Left>", lambda e: self._prev())
        self.bind("<Right>", lambda e: self._next())
    
    def _open_management_panel(self):
        """Open the management panel for list operations."""
        panel = ManagementPanel(self.pokemon_list, self._on_list_modified)
    
    def _on_list_modified(self):
        """Callback when list is modified through management panel."""
        # If list is empty, disable navigation
        if self.pokemon_list.is_empty():
            self.current_node = None
            return
        
        # If current node was deleted, move to head
        if self.current_node is None or self.pokemon_list.get_position_of_node(self.current_node) == -1:
            self.current_node = self.pokemon_list.get_head()
        
        self._update_display()
    
    def _prev(self):
        """Navigate to previous using pointer.prev."""
        if self.current_node:
            self.current_node = self.pokemon_list.get_previous_node(self.current_node)
            self._update_display()
    
    def _next(self):
        """Navigate to next using pointer.next."""
        if self.current_node:
            self.current_node = self.pokemon_list.get_next_node(self.current_node)
            self._update_display()
    
    def _update_display(self):
        """Update display with new Pokémon."""
        # Safety check: if list is empty or node is invalid
        if self.current_node is None or self.pokemon_list.is_empty():
            return
        
        self.card.update_pokemon(
            self.current_node.data,
            self.current_node.prev.data,
            self.current_node.next.data
        )
        
        pos = self.pokemon_list.get_position_of_node(self.current_node)
        total = self.pokemon_list.get_size()
        
        self.status_frame.update_position(pos, total)
    
    def run(self):
        """Start the application main loop."""
        self.mainloop()
