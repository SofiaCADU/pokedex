# pokedex_app/base/app.py

from flask import Flask, render_template

app = Flask(__name__)

# Base de datos ficticia de Pokémon
pokedex = [
    {"id": 1, "nombre": "Bulbasaur", "tipo": "Planta/Veneno", "imagen": "bulbasaur.png", "poder": 45, "altura": "0.7m", "peso": "6.9kg"},
    {"id": 4, "nombre": "Charmander", "tipo": "Fuego", "imagen": "charmander.png", "poder": 39, "altura": "0.6m", "peso": "8.5kg"},
    {"id": 7, "nombre": "Squirtle", "tipo": "Agua", "imagen": "squirtle.png", "poder": 44, "altura": "0.5m", "peso": "9.0kg"},
    {"id": 25, "nombre": "Pikachu", "tipo": "Eléctrico", "imagen": "pikachu.png", "poder": 35, "altura": "0.4m", "peso": "6.0kg"},
    {"id": 39, "nombre": "Jigglypuff", "tipo": "Normal/Hada", "imagen": "jigglypuff.png", "poder": 115, "altura": "0.5m", "peso": "5.5kg"},
    {"id": 52, "nombre": "Meowth", "tipo": "Normal", "imagen": "meowth.png", "poder": 40, "altura": "0.4m", "peso": "4.2kg"},
    {"id": 54, "nombre": "Psyduck", "tipo": "Agua", "imagen": "psyduck.png", "poder": 50, "altura": "0.8m", "peso": "19.6kg"},
    {"id": 94, "nombre": "Gengar", "tipo": "Fantasma/Veneno", "imagen": "gengar.png", "poder": 60, "altura": "1.5m", "peso": "40.5kg"},
    {"id": 95, "nombre": "Onix", "tipo": "Roca/Tierra", "imagen": "onix.png", "poder": 35, "altura": "8.8m", "peso": "210.0kg"},
    {"id": 143, "nombre": "Snorlax", "tipo": "Normal", "imagen": "snorlax.png", "poder": 160, "altura": "2.1m", "peso": "460.0kg"}
]

# Ruta para mostrar todos los Pokémon
@app.route("/pokemons")
def mostrar_todos_los_pokemons():
   return render_template("pokemons.html", pokedex=pokedex)

# Ruta para mostrar un Pokémon por nombre
@app.route('/pokemons/<nombre>', methods=['GET'])
def mostrar_pokemon_por_nombre(nombre):
    """Buscar por nombre y mostrar la plantilla de detalle."""
    pokemon = next((p for p in pokedex if p['nombre'].lower() == nombre.lower()), None)
    if pokemon:
        return render_template("pokemons.html", pokemon=pokemon)
    else:
        return pokemon_no_encontrado("Pokémon no encontrado.")

# Ruta para mostrar un Pokémon por número en la Pokédex
@app.route("/pokemon/<int:id>")
def mostrar_pokemon_por_id(id):
    for pokemon in pokedex:
        if pokemon["id"] == id:
            return render_template("pokemons.html", pokemon=pokemon)
    return pokemon_no_encontrado(f"El Pokémon con ID {id} no fue encontrado.")

# Ruta para mostrar una cantidad específica de Pokémon
@app.route('/pokemons/cantidad/<int:cantidad>', methods=['GET'])
def mostrar_pokemon_por_cantidad(cantidad):
    if cantidad <= 0 or cantidad > len(pokedex):
        return pokemon_no_encontrado("Cantidad de Pokémon no válida.")
    seleccionados = pokedex[:cantidad]
    # Pasamos la lista seleccionada con la misma clave que usa la plantilla: 'pokedex'
    return render_template("pokemons.html", pokedex=seleccionados)

# Error cuando no se encuentra un Pokémon
def pokemon_no_encontrado(mensaje: str):
   """Función simple para renderizar la página 404 con un mensaje."""
   return render_template("404.html", mensaje=mensaje)

if __name__ == "__main__":
   app.run(debug=True)
