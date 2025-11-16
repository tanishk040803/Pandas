import pandas as pd

#. series -- pandas are 1 dimensional array that can hold any data type 
#think of it like a single column in a spread sheet

data = [100,102,104] # datatype can change according to the input .

series= pd.Series(data,index=["a","b","c"]) #we can also customize index
series.loc["a"]=200
print(series)


print(series.loc["a"]) 
print(series.iloc[1]) #using index

#print(series[series>=150])


calories = { 
    "day1":1750,
    "day2":1600,
       "day3":2000,
    "day4":1900,
            }

series1=pd.Series(calories)

series1.loc["day3"]+=500