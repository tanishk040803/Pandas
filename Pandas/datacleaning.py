# Data cleaning - the process of fixing/ removing 
#                 incomplete,incorrect or irrelevant data
#                 -75% of the work in panda is data cleaning

import pandas as pd

df=pd.read_csv("pokemons.csv")

#1. drop irrelevant columns
#df=df.drop(columns=["Legendary","No"])


#2.Handle missing data
#df=df.dropna(subset=["Type2"]) #it basically removed the whole row for the pokemons that doesnt have any secind type 
#                              that means type2 is NaN for them so it removed all those rows.

#3. filling not availble values
#df=df.fillna({"Type2": "None"})


#4.fixing inconsistent values
#df["Type1"]= df["Type1"].replace({"Grass": "Wild","Water":"Aqua"}) #this basically used to replace anything .


#5.standardize text
#df["Name"]=df["Name"].str.lower()


#6.fixing data types - it converted 1 0 into true or false
#df["Legendary"]=df["Legendary"].astype(bool)


#7.remove duplicates
#df=df.drop_duplicates()
print(df.to_string())

