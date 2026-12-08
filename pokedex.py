pokedex = [
    "Bulbasaur",
    "Ivysaur",
    "Venusaur",
    "Charmander",
    "Charmeleon",
    "Charizard",
    "Squirtle",
    "Wartortle",
    "Blastoise",
    "Caterpie",
    "Metapod",
    "Butterfree",
    "Weedle",
    "Kakuna",
    "Beedrill",
    "Pidgey",
    "Pidgeotto",
    "Pidgeot",
    "Rattata",
    "Raticate",
    "Spearow",
    "Fearow",
    "Ekans",
    "Arbok",
    "Pikachu",
    "Raichu",
    "Sandshrew",
    "Sandslash",
    "Nidoran♀",
    "Nidorina",
    "Nidoqueen"
]

length = len(pokedex)
print(pokedex[length - 1])

index_17 = pokedex[17]
print(index_17)

Pikachu_index = pokedex.index('Pikachu')
Raticate_index = pokedex.index('Raticate')
Caterpie_index = pokedex.index('Caterpie')
Squirtle_index = pokedex.index('Squirtle')

print(f'''
Pikachu number is {Pikachu_index + 1}
Raticate number is {Raticate_index + 1}
Caterpie number is {Caterpie_index + 1}
Squirtle number is {Squirtle_index + 1}
''')

pokedex.append('Nidorino')
pokedex.insert(-1, 'Nidoran')
pokedex.insert(11, 'Trollizard')
removed_troll = pokedex.pop(11)

pokemon_sorted_by_alpha = sorted(pokedex)
