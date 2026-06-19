from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, lower, when
from pyspark.sql.types import StructType, StructField, StringType

schema = StructType([
    StructField("platform", StringType(), True),
    StructField("author", StringType(), True),
    StructField("text", StringType(), True),
    StructField("keyword", StringType(), True),
    StructField("created_at", StringType(), True),
])

spark = SparkSession.builder.appName("SocialMediaSentimentStreaming").getOrCreate()
spark.sparkContext.setLogLevel("WARN")

raw = spark.readStream.format("kafka")     .option("kafka.bootstrap.servers", "localhost:9092")     .option("subscribe", "social-posts")     .option("startingOffsets", "latest")     .load()

posts = raw.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")

scored = posts.withColumn(
    "sentiment",
    when(lower(col("text")).rlike("great|fast|helpful|excellent|easy|good"), "positive")
    .when(lower(col("text")).rlike("bad|slow|issue|failed|expensive|problem"), "negative")
    .otherwise("neutral")
)

query = scored.writeStream.outputMode("append").format("console").option("truncate", False).start()
query.awaitTermination()
