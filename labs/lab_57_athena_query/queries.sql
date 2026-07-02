-- Create an external table from the transformed data
CREATE EXTERNAL TABLE IF NOT EXISTS lab_57_database.transformed_table (
  id INT,
  name STRING
)
STORED AS PARQUET
LOCATION 's3://my-datalake/transformed/'
tblproperties ("parquet.compress"="SNAPPY");

-- Sample query to retrieve data
SELECT * FROM lab_57_database.transformed_table LIMIT 10;
