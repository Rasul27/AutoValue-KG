SELECT b.name, COUNT(*) AS ads, ROUND(AVG(l.price)) AS mean_kgs
FROM listings l JOIN models m ON l.model_id=m.id JOIN brands b ON m.brand_id=b.id
GROUP BY b.id ORDER BY ads DESC;

SELECT city, COUNT(*) AS ads FROM listings GROUP BY city ORDER BY ads DESC;

SELECT m.name, l.year, l.price, l.city FROM listings l
JOIN models m ON m.id=l.model_id WHERE m.name='Toyota Camry' ORDER BY l.year;

SELECT year/5*5 AS cohort, COUNT(*) AS ads, ROUND(AVG(price)) AS mean_kgs
FROM listings GROUP BY cohort ORDER BY cohort;
