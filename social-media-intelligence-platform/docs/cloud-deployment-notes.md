# AWS Deployment Notes

Recommended AWS mapping:

- Kafka: Amazon MSK
- Streaming: Amazon EMR, AWS Glue Streaming, or EKS-hosted Spark
- Storage: Amazon S3 + PostgreSQL/RDS
- Backend API: ECS Fargate or EKS
- Frontend: S3 + CloudFront
- Monitoring: CloudWatch, OpenSearch dashboards, and application logs
