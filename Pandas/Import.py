import pandas as pd 

df = pd.read_csv("customers.csv",index_col="First Name") # read_json: for json file
#print(df.to_string()) #this gives the whole file in output
#print(df.iloc[0])

#selection by column 
#print(df["First Name"].to_string())  #without to string it will only print first 5 and last 5.

#print(df.columns.tolist())
#print(df[["First Name","City","Country"]].to_string())

#selection by row

#result = df[df["First Name"] == "Sheryl"][["First Name", "City", "Country"]]
#print(result)


#print(df.iloc[0:11:2,0:3]) #this gives every second row - 0 ,2 ,4 ,6 ,8 ,after comma it gives three coloms.
"""
customer =input("enter a customer's name :  ")

try:

    print(df.loc[customer])
except KeyError:
    print(f"{customer} not found") #this is to find anyone by thier name
"""