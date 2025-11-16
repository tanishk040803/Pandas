import pandas as pd

df=pd.read_csv("pokemons.csv")

#aggregate function - Reduces a set of value into as single summary value 
 #                     Used to summarize and analyze data
 #                     Often used with groupby() function


#Whole Dataframe
#print(df.mean(numeric_only=True))  #without numeric only it will throw error if there is any variable included column
#print(df.sum(numeric_only=True))
#print(df.min(numeric_only=True))
#print(df.max(numeric_only=True))
#print(df.count()) #count will not include any null values + it will automatically count the not numerics too

#single column
#print(df["Height"].mean(numeric_only=True))  
#print(df["Weight"].sum(numeric_only=True))
#print(df.min(numeric_only=True))
#print(df.max(numeric_only=True))
#print(df.count())

group = df.groupby("Type1")

print(group["Height"].mean()) #average height of the types that are in type 1 column
print(group["Height"].sum()) #sum of height of the types that are in type 1 column
print(group["Height"].min()) 