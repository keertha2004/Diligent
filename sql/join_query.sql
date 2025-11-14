SELECT
    gdp.year,
    gdp.gdp_value,
    inflation.inflation_rate,
    employment.employment_rate
FROM gdp
INNER JOIN inflation ON gdp.year = inflation.year
INNER JOIN employment ON gdp.year = employment.year
WHERE gdp.year BETWEEN 2010 AND 2020
ORDER BY gdp.year ASC;
