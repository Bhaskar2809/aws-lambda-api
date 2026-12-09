# aws-lambda-api

Simple serverless API on AWS: a Python Lambda function behind an API Gateway HTTP API, defined with AWS SAM.

## Endpoints
- `GET /hello?name=Bhaskar`
- `GET /health`

## Run locally
Requires the [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html) and Docker.
```bash
sam build
sam local start-api
```

## Deploy manually
Requires an AWS account and configured credentials (`aws configure`).
```bash
sam build
sam deploy --guided
```
The API URL is printed in the stack outputs.

## Deploy automatically with GitHub Actions
1. In AWS IAM, create a user (or role) with permission to deploy CloudFormation/Lambda/API Gateway/S3/IAM, and create an access key.
2. In this repo: Settings -> Secrets and variables -> Actions, add `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`.
3. Move `deploy.yml.example` to `.github/workflows/deploy.yml` (GitHub web UI: Add file -> Create new file, paste the contents) and set `AWS_REGION`.
4. Push to `main`; the workflow builds and deploys the stack.
