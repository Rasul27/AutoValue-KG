# AutoValue KG | Defence practice
Nurbaev Rasulbek and Gairatbekov Kasymbek, COMCEH-23

Open Report.html in a browser. Use left and right arrows. Both partners should rehearse all eight screens.

1. Why regression? The target is a continuous amount in KGS. Classification would require artificial price bands.
2. Why store separate tables? A model belongs to a brand and many ads can reference that model. Foreign keys prevent orphan records.
3. What prevents leakage? The target is excluded and the encoder fits on training rows. Reposted ads remain a risk.
4. Does 0.786 mean 78.6% correct? No. It measures the reduction in squared error relative to predicting the test mean.
5. Why report two MAEs for the forest? 216,899 comes from one split. 255,878 averages five validation folds and shows the result depends on which cars were held out.
6. Why can a rare car get a poor estimate? Few similar examples exist. The forest combines information from other vehicles.
7. What does check.py do? It checks relationships, SQL, routes and price boundaries, then repeats evaluation on five folds.
8. What would you improve? Collect listing dates and IDs, verify used status, add mileage and evaluate on future ads.
