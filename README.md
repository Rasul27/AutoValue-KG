# AutoValue KG
Nurbaev Rasulbek and Gairatbekov Kasymbek | COMCEH-23

Extract the entire archive. On Windows with Python 3.14 installed, double-click start.cmd or run in PowerShell from this directory

    py -m pip install -r requirements.txt
    py app.py

Open http://127.0.0.1:5050/ and choose Toyota Camry, 2015. Stop with Ctrl+C. Run py check.py separately to verify SQL, Flask responses and five-fold validation. Both scripts rebuild market.db from cars.tsv, replacing the three project tables. Keep the original TSV unchanged.

Open Report.html alongside schema.png for the English report and presentation. Use arrow keys. See AI_Log.md and Defence.md. The Russian dashboard shows asking prices in KGS. Data source https://lalafo.kg/kyrgyzstan/avtomobili-s-probegom (page 1 and ?page=2 through ?page=10). The page column tracks the snapshot page. Listings change over time.
Online demo: https://rasul27.github.io/AutoValue-KG/demo.html (precomputed model outputs, rebuild with py build_demo.py).
