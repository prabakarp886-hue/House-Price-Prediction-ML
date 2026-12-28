import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
n=int(input("Enter number of houses: "))
area=list(map(float,input("Enter all areas: ").split()))
bedrooms=list(map(int,input("Enter all bedrooms: ").split()))
bathrooms=list(map(int,input("Enter all bathrooms: ").split()))
age=list(map(int,input("Enter all house ages: ").split()))
price=list(map(float,input("Enter all house prices: ").split()))
df=pd.DataFrame({"Area":area,"Bedrooms":bedrooms,"Bathrooms":bathrooms,"Age":age,"Price":price})
print(df)
X=df[["Area","Bedrooms","Bathrooms","Age"]]
y=df["Price"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
model=LinearRegression()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
print("MSE:",mean_squared_error(y_test,y_pred))
print("MAE:",mean_absolute_error(y_test,y_pred))
print("R2 Score:",r2_score(y_test,y_pred))
new_area=float(input("Enter new house area: "))
new_bedrooms=int(input("Enter bedrooms: "))
new_bathrooms=int(input("Enter bathrooms: "))
new_age=int(input("Enter house age: "))
new_house=pd.DataFrame({"Area":[new_area],"Bedrooms":[new_bedrooms],"Bathrooms":[new_bathrooms],"Age":[new_age]})
predicted_price=model.predict(new_house)
print("Predicted House Price: ₹",round(predicted_price[0],2),"Lakhs")
