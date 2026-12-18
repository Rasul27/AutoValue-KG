from pathlib import Path
import sqlite3
import pandas as pd
import numpy as np
from flask import Flask, render_template, request
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline

root = Path(__file__).parent
raw = pd.read_csv(root/'cars.tsv', sep='\t', quoting=3)
d = raw.query('1980 <= year <= 2025 and 50000 <= price <= 10000000').copy()
d['brand'] = d.car.str.split().str[0]
d['liters'] = d.spec.str.extract(r'^([\d.]+) л')[0].astype(float)
d = d.drop_duplicates(['car','year','spec','city','price']).reset_index(drop=True)
with sqlite3.connect(root/'market.db') as db:
    db.executescript((root/'schema.sql').read_text())
    for i,r in d.iterrows():
        db.execute('INSERT OR IGNORE INTO brands(name) VALUES(?)',(r.brand,))
        db.execute('INSERT OR IGNORE INTO models(name,brand_id) SELECT ?,id FROM brands WHERE name=?',(r.car,r.brand))
        db.execute('INSERT INTO listings SELECT ?,id,?,?,?,?,? FROM models WHERE name=?',
                   (i,r.year,r.price,r.city,r.spec,r.page,r.car))
    cities = (pd.read_sql('SELECT city,count(*) n FROM listings GROUP BY city ORDER BY n DESC LIMIT 4',db))
db.close()

features = ['year','brand','car','liters']
X = d[features].fillna({'liters':-1})
a,b,y,z = train_test_split(X,d.price,test_size=.2,random_state=42)
scores = []
def model(estimator):
    return make_pipeline(ColumnTransformer([
        ('categories', OneHotEncoder(handle_unknown='ignore',sparse_output=False),['brand','car']),
        ('numbers','passthrough',['year','liters'])
    ]),estimator)

for name,est in [('Mean',DummyRegressor()),('Linear',LinearRegression()),
                 ('Forest',RandomForestRegressor(n_estimators=150,min_samples_leaf=2,random_state=42))]:
    pred = model(est).fit(a,y).predict(b)
    scores.append([name,round(mean_absolute_error(z,pred)),round(np.sqrt(mean_squared_error(z,pred))),round(r2_score(z,pred),3)])
print(len(raw),len(d),len(z),scores,d.car.nunique(),d.liters.isna().sum())
forest = model(RandomForestRegressor(n_estimators=150,min_samples_leaf=2,random_state=42)).fit(X,d.price)
app = Flask(__name__, template_folder=str(root))
@app.get('/')
def home():
    car = request.args.get('car','')
    if car not in d.car.values: car = ''
    sub = d[d.car==car] if car in d.car.values else d
    year = request.args.get('year',int(sub.year.median()),type=int)
    price = None
    if car in d.car.values and sub.year.min() <= year <= sub.year.max():
        row = X.loc[sub.index].iloc[[0]].copy()
        row['year'] = year
        row['liters'] = sub.liters.median() if sub.liters.notna().any() else -1
        price = round(forest.predict(row)[0])
    bars = sub.groupby((sub.year//5)*5).price.median().astype(int).to_dict()
    return render_template('index.html',cars=sorted(d.car.unique()),car=car,year=year,
        price=price,rows=sub.sort_values('price').to_dict('records'),bars=bars,
        top=max(bars.values()),median=int(sub.price.median()),scores=scores,cities=cities.to_dict("records"))
if __name__=='__main__':
    app.run(port=5050)


