import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

# Define source and target paths
source_path = "s3://my-datalake/raw/"
target_path = "s3://my-datalake/transformed/"

# Read from Raw Zone
datasource = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    connection_options={"paths": [source_path]},
    format="csv",
    format_options={"withHeader": True}
)

# Apply Mapping (Transformation)
transformed_data = ApplyMapping.apply(
    frame=datasource,
    mappings=[("id", "string", "id", "int"), ("name", "string", "name", "string")]
)

# Write to Transformed Zone in Parquet
glueContext.write_dynamic_frame.from_options(
    frame=transformed_data,
    connection_type="s3",
    connection_options={"path": target_path},
    format="parquet"
)

job.commit()
