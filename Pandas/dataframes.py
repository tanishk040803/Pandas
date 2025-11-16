#Dataframes are a tabular data structure with rows and columns (2 dimensional)
#similar to an excel spreadsheet

import pandas as pd

data ={"Name":["spongebob" ,"patrick" ,"sqidward"],
       "Age":[30,35,50],
       
       }

df=pd.DataFrame(data,index= ["agent1","agent2","agent3"])

#adding a new column.
df["job"]= ["cbi","police","raw"]

#adding  new rows
new_rows = pd.DataFrame([{"Name": "Sandy" ,"Age":40 ,"job":"cid"},
                        {"Name": "crabs" ,"Age":42 ,"job":"cook"}],
                       index=["agent4","agent5"])
df=pd.concat([df,new_rows])


print(df)

print(df.loc["agent1"]) 
print(df.iloc[1])

