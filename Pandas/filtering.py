import pandas as pd

#filtering means keeping the rows that match a condition
df =pd.read_csv("pokemons.csv")
tall_pokemon=df[df["Height"]>=2]

print(tall_pokemon)


legendary=df[df["Legendary"]==1] #or true

print(legendary)

water_pokemon=df[(df["Type1"] == "Water") |
                 (df["Type2"]  =="Water")]

print(water_pokemon)

fire_flying=df[(df["Type1"] == "Fire") &
                 (df["Type2"]  =="Flying")]

print(fire_flying)