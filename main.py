from fastapi import FastAPI
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI()

pokemons = [
    {"id": 1, "name": "Bulbasaur", "type": ["Grass", "Poison"], "weight": 6.9},
    {"id": 2, "name": "Charmander", "type": ["Fire"], "weight": 8.5},
    {"id": 3, "name": "Squirtle", "type": ["Water"], "weight": 9.0},
]

class PokemonModel(BaseModel):
    name: Optional[str] = None
    type: Optional[List[str]] = None
    weight: Optional[float] = None


@app.get("/")
def root():
    return {"message": "Bienvenue dans le mini-Pokedex"}


@app.get("/pokemons")
def get_all_pokemons():
    return pokemons


@app.get("/pokemons/{id}")
def get_pokemon_by_Id(id:int):

    for pokemon in pokemons:
        if pokemon["id"] == id :
            return pokemon
    return {"Sorry, catch this Pokemon first !"}


@app.put("/pokemon/{id}")
def update_pokemon(id:int , pokeUpdate:PokemonModel):

    for pokemon in pokemons :
        if pokemon["id"] == id :
           
           if pokeUpdate.name is not None : 
                pokemon["name"] = pokeUpdate.name

           if pokeUpdate.type is not None :
                pokemon["type"] = pokeUpdate.type

           if pokeUpdate.weight is not None :
                pokemon["weight"] = pokeUpdate.weight

        return f"pokemon mis à jour"