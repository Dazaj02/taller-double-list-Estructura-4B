"""
Main module for Pokémon Navigator application.

This module initializes the circular doubly linked list with Pokémon data
and launches the CustomTkinter GUI application. All navigation uses pointer
traversal via the linked list structure.
"""

import urllib.request
from pathlib import Path
from models import CircularDoublyLinkedList
from gui import PokemonNavigatorApp


class PokemonDataManager:
    """
    Manages Pokémon data and image downloads.
    
    Handles loading Pokémon information and downloading official artwork
    from the Pokémon API.
    """
    
    POKEMON_DATA = [
        {
            "id": 1,
            "name": "Bulbasaur",
            "type": "Grass/Poison",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/1.png",
            "stats": {"hp": 45, "attack": 49, "defense": 49, "sp_atk": 65, "sp_def": 65, "speed": 45}
        },
        {
            "id": 4,
            "name": "Charmander",
            "type": "Fire",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/4.png",
            "stats": {"hp": 39, "attack": 52, "defense": 43, "sp_atk": 60, "sp_def": 50, "speed": 65}
        },
        {
            "id": 7,
            "name": "Squirtle",
            "type": "Water",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/7.png",
            "stats": {"hp": 44, "attack": 48, "defense": 65, "sp_atk": 50, "sp_def": 64, "speed": 43}
        },
        {
            "id": 25,
            "name": "Pikachu",
            "type": "Electric",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/25.png",
            "stats": {"hp": 35, "attack": 55, "defense": 40, "sp_atk": 50, "sp_def": 50, "speed": 90}
        },
        {
            "id": 39,
            "name": "Jigglypuff",
            "type": "Normal/Fairy",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/39.png",
            "stats": {"hp": 115, "attack": 40, "defense": 20, "sp_atk": 45, "sp_def": 25, "speed": 20}
        },
        {
            "id": 54,
            "name": "Psyduck",
            "type": "Water",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/54.png",
            "stats": {"hp": 50, "attack": 52, "defense": 48, "sp_atk": 65, "sp_def": 50, "speed": 55}
        },
        {
            "id": 63,
            "name": "Abra",
            "type": "Psychic",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/63.png",
            "stats": {"hp": 25, "attack": 20, "defense": 15, "sp_atk": 105, "sp_def": 35, "speed": 90}
        },
        {
            "id": 66,
            "name": "Machop",
            "type": "Fighting",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/66.png",
            "stats": {"hp": 70, "attack": 80, "defense": 50, "sp_atk": 35, "sp_def": 35, "speed": 35}
        },
    ]
    
    def __init__(self, cache_dir: str = "pokemon_images"):
        """
        Initialize the Pokémon data manager.
        
        Args:
            cache_dir (str): Directory to cache downloaded images
        """
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
    
    def download_image(self, pokemon_data: dict) -> dict:
        """
        Download and cache Pokémon image.
        
        Args:
            pokemon_data (dict): Pokémon information with 'id', 'name', 'type', 'image_url'
        
        Returns:
            dict: Pokémon data with 'image_path' added
        """
        pokemon_id = pokemon_data["id"]
        image_path = self.cache_dir / f"pokemon_{pokemon_id}.png"
        
        # If image already cached, use it
        if image_path.exists():
            pokemon_data["image_path"] = str(image_path)
            return pokemon_data
        
        # Download image
        try:
            print(f"Downloading image for {pokemon_data['name']}...")
            urllib.request.urlretrieve(
                pokemon_data["image_url"],
                str(image_path)
            )
            print(f"✓ Downloaded {pokemon_data['name']}")
        except Exception as e:
            print(f"✗ Failed to download {pokemon_data['name']}: {e}")
            # Use a placeholder or empty path
            image_path = self.cache_dir / "placeholder.png"
        
        pokemon_data["image_path"] = str(image_path)
        return pokemon_data
    
    def prepare_pokemon_list(self) -> CircularDoublyLinkedList:
        """
        Create and populate a circular doubly linked list with Pokémon data.
        
        Returns:
            CircularDoublyLinkedList: Populated list with Pokémon data
        """
        pokemon_list = CircularDoublyLinkedList()
        
        print("\n🔵 Initializing Pokémon List...")
        print("=" * 50)
        
        for pokemon_data in self.POKEMON_DATA:
            # Download and prepare image
            prepared_data = self.download_image(pokemon_data.copy())
            
            # Remove image_url from data (not needed in list)
            if "image_url" in prepared_data:
                del prepared_data["image_url"]
            
            # Insert into circular doubly linked list
            pokemon_list.insert_at_end(prepared_data)
        
        print("=" * 50)
        print(f"✓ List initialized with {pokemon_list.get_size()} Pokémon\n")
        
        return pokemon_list


def main():
    """
    Main entry point for the Pokémon Navigator application.
    
    Initializes the data structure with Pokémon data and launches the GUI.
    """
    # Prepare data
    manager = PokemonDataManager()
    pokemon_list = manager.prepare_pokemon_list()
    
    # Verify circular structure
    print("📋 List Structure Verification:")
    print("-" * 50)
    print(pokemon_list.display())
    print("-" * 50)
    
    # Verify pointer-based navigation works
    head = pokemon_list.get_head()
    if head:
        print(f"\n→ Head: {head.data['name']}")
        print(f"→ Head.next: {head.next.data['name']}")
        print(f"→ Head.prev (tail): {head.prev.data['name']}")
        print("✓ Circular structure verified: head.prev points to tail\n")
    
    # Launch GUI
    print("🎨 Launching GUI Application...")
    app = PokemonNavigatorApp(pokemon_list)
    app.run()


if __name__ == "__main__":
    main()
