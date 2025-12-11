import pandas as pd

df = pd.read_csv(r'F:\Courses\instant\pandas\data set\london houses 1.csv')
print(df.info())

print('________________________________')

# print(df.head(5))
# print(df.tail(5))

print('________________________________')
print(df.describe()['Price'])
print('________________________________')

check_missing_values = df.isna().sum()
print(check_missing_values)

print('________________________________')
Q3 =  2.390500e+06
Q1 =  1.161400e+06

IQR = Q3 - Q1
upper_bound = Q3 + 1.5 * IQR
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
print('________________________________')

upper_outlier = df[df['Price'] > upper_bound] 
print('outlier is ' , upper_outlier)
print('________________________________')

lower_outlier = df[df['Price'] < lower_bound] 
print('outlier is ' , lower_outlier)



print('________________________________')
top_prices = df['Price'].sort_values(ascending=False).head(5) 
print(top_prices)


print('________________________________')

details_about_the_most_expensive_house = df[df['Price'] == df['Price'].max()][['Address' , 'Neighborhood' , 'Building Age' , 'Building Status' , 'View' , 'Price']]
print(details_about_the_most_expensive_house)
print('________________________________')

details_about_the_most_cheap_house = df[df['Price'] == df['Price'].min()][['Address' , 'Neighborhood' , 'Building Age' , 'Building Status' , 'View' , 'Price']]
print(details_about_the_most_cheap_house)
print('________________________________')

Neighborhood = df.pivot_table(index='Neighborhood' , values='Price' , aggfunc='mean')
Neighborhood.sort_values(by='Price' , ascending=False)
print(Neighborhood)
print('________________________________')

View = df.pivot_table(index='View' , values='Price' ,aggfunc='mean')
View.sort_values(by='Price' , ascending=False)
print(View)
print('________________________________')

print(View.iloc[0:3])

# with pd.ExcelWriter('Data Set of houses1.xlsx') as data:
#     df.to_excel(data , sheet_name='Main' , index=False)
#     Neighborhood.to_excel(data , sheet_name='Neighborhood' , index=True)
#     View.to_excel(data , sheet_name='View' , index=True)
 


