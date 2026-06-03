import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import MinMaxScaler
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

data = pd.read_csv('data/Mall_Customers.csv')

categorical_columns = [col for col in data.columns
                       if data[col].nunique() < 10 
                       and data[col].dtype == 'str']

categorical_transformer = Pipeline(steps = [
    ('OHN', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(transformers=[
    ('cat', categorical_transformer,categorical_columns)
], remainder='passthrough')

preprocessor.fit(data)
new_columns = preprocessor.get_feature_names_out()
new_columns = [col.replace('cat__', '').replace('remainder__', "") for col in new_columns]

data = pd.DataFrame(
    preprocessor.transform(data),
    columns = new_columns,
    index = data.index
)

#Feature engineering
data['Income_to_spending_ratio'] = data['Annual Income (k$)'] / data['Spending Score (1-100)']

#Age Column
data['GenZ'] = data.Age <= 29
data['Millenials'] = data.Age <= 45
data['GenX'] = data.Age <= 60
data['Boomers'] = data.Age > 60

#Annual Income 
data['Lower_income'] = data['Annual Income (k$)'] <= 40
data['Middle_income'] = data['Annual Income (k$)'] <= 70
data['High_income'] = data['Annual Income (k$)'] > 70

#Spending Score 
data['lower_spender'] = data['Spending Score (1-100)'] <= 30
data['Average_spender'] = data['Spending Score (1-100)'] <=60
data['Higher_spender'] = data['Spending Score (1-100)'] > 60

data.to_csv('outputs/results/customers_unscaled_data.csv', index= False)
df1 = data.copy()

#Scaling
scaler = MinMaxScaler()
cols_to_scale = ['Annual Income (k$)',
                 'Spending Score (1-100)',
                 'Age',
                 'Income_to_spending_ratio']
df1[cols_to_scale] = scaler.fit_transform(df1[cols_to_scale])

df1.to_csv('outputs/results/customers_scaled_data.csv', index = False)
