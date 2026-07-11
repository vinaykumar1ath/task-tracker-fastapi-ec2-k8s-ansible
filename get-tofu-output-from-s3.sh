BUCKET="state-files-218173910006-us-east-1-an"
BUCKET_PATH="task-tracker-fastapi-1/task-tracker-fastapi-ec2-k8s"

aws s3 cp s3://${BUCKET}/${BUCKET_PATH}/ttfek-tofu-output.json ~/ttfek-tofu-output.json
