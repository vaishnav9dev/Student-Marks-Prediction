import matplotlib.pyplot as plt
import pandas as pd

data={
    'Study_Hours':[1,2,3,4,5,6,7,8],
    'Marks':[20,30,40,50,60,70,80,90]
}

#Convert Dictionary into Dataframe
#Tabular dataframe same as Excel
df=pd.DataFrame(data)

plt.scatter(df['Study_Hours'],df['Marks'])

plt.xlabel('Study_Hours')
plt.ylabel('Marks')
plt.title('Study_Hours vs Exam Marks')

plt.show()
