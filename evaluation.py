import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


data={
    'Study_Hours':[1,2,3,4,5,6,7,8],
    'Marks':[20,30,40,50,60,70,80,90]
}

#Convert Dictionary into Dataframe
#Tabular dataframe same as Excel
df=pd.DataFrame(data)

#print Dataframe
print(df)

# Features (Input)
#We use double [] because it requires input as 2D input
X = df[['Study_Hours']]

# Target (Output)
#Output is 1D series
y = df['Marks']

print("Features:")
print(X)

print("\nTarget:")
print(y)

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

print("Training Features: ")
print(X_train)

print("Testing Features: ")
print(X_test)


#Creating model
model=LinearRegression()

#Train model
#fit() tells model to learn relationship between input and target using training data
#Internally it finds coeeficients to minimize MSE
model.fit(X_train,y_train)

print("Model Training completed")


new_students = pd.DataFrame({
    'Study_Hours': [6, 9]
})

predictions = model.predict(new_students)

print("Predicted marks:", predictions)


# Actual marks from testing data
y_actual = y_test

# Predict marks using our trained model
y_predicted = model.predict(X_test)

# Calculate evaluation metrics
#Mean absolute error avg of absolute errors
mae = mean_absolute_error(y_actual, y_predicted)

#Mean Squared Errors avg of squared errors
mse = mean_squared_error(y_actual, y_predicted)

#Root Mean Squared Errors square root of Mean Squared Error
rmse = mse ** 0.5

#R^2 score
r2 = r2_score(y_actual, y_predicted)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)
