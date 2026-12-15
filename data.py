import pandas as pd

data={
    'Study_Hours':[1,2,3,4,5,6,7,8],
    'Marks':[20,30,40,50,60,70,80,90]
}

#Convert Dictionary into Dataframe
#Tabular dataframe same as Excel
df=pd.DataFrame(data)

#print Dataframe
print(df)



