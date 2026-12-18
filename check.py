import app as p
from sklearn.model_selection import KFold, cross_val_score
import sqlite3
with sqlite3.connect(p.root/'market.db') as db:
    assert not db.execute('pragma foreign_key_check').fetchall()
    assert db.execute('select count(*) from listings').fetchone()[0]==len(p.d)
    for sql in (p.root/'queries.sql').read_text(encoding='utf-8-sig').split(';'):
        if sql.strip():
            assert db.execute(sql).fetchall()
client=p.app.test_client()
for url in ['/', '/?car=Toyota+Camry&year=2015','/?car=Toyota+Camry&year=1980','/?car=unknown']:
    res=client.get(url)
    assert res.status_code==200
    assert ('Random Forest ≈' in res.text)==('2015' in url)
print('Checks passed')
print(p.d.price.median(),p.d.groupby(p.d.year//5*5).price.median().to_dict())
print('before dedup',len(p.raw.query('1980 <= year <= 2025 and 50000 <= price <= 10000000')))
for estimator in [p.DummyRegressor(),p.LinearRegression(),p.RandomForestRegressor(n_estimators=150,min_samples_leaf=2,random_state=42)]:
    errors=-cross_val_score(p.model(estimator),p.X,p.d.price,cv=KFold(5,shuffle=True,random_state=42),scoring='neg_mean_absolute_error')
    print(type(estimator).__name__,errors.round(),round(errors.mean()))
