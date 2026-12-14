# 10: AWS Lambda Basics

**Date:** [14-12-2026]
**Region:** [e.g. eu-west-1]
**Runtime:** [e.g. Python 3.x]

## Goal

Run code without managing servers, and trigger it from a test event, a URL, an SQS queue and a schedule.

## What I did

### Part A: First function

1. Created `my-first-function` (Author from scratch, default execution role)
2. Added the handler code (saved in this folder as `lambda_function.py`)
3. Deployed and ran a test event
4. Found my `print` output in CloudWatch Logs under `/aws/lambda/my-first-function`

### Part B: Function URL

1. Created a Function URL with auth type NONE (practice only)
2. Opened it in the browser: [what it returned]
3. Deleted the URL afterward: [yes/no]

### Part C: SQS trigger

1. Added `my-first-queue` as a trigger
2. Attached `AWSLambdaSQSQueueExecutionRole` to the execution role
3. Sent a message from the SQS console
4. Logs showed: [e.g. "Processing message: ..."]

### Part D: Schedule with EventBridge

1. Created a rule with `rate(5 minutes)` targeting my function
2. Checked CloudWatch logs for the scheduled runs: [yes/no]
3. Deleted the rule afterward: [yes/no]

## Test event

```json
{
  "name": "Isaac"
}
```

## Result

```json
{
  "statusCode": 200,
  "body": "Hello Isaac, from Lambda!"
}
```

## Key concepts

- **Function:** my code plus its configuration
- **Handler:** the entry point Lambda calls first
- **Event:** the JSON input that triggers the function
- **Trigger:** the service that invokes it (SQS, EventBridge, S3, etc.)
- **Execution role:** the IAM role that defines what the function can do
- **Cold start:** a short delay the first time a function runs
- **Limits:** 15 minute max run time, 128 MB to 10 GB memory, default timeout 3 seconds

## What CloudWatch showed

- 2026-12-14T12:17:22.743Z Received event: {"name": "Kaysap"}
- REPORT RequestId: a14bbc6c-6e3c-42d2-ba61-bb5f7e323b80 Duration: 1.62 ms Billed Duration: 80 ms Memory Size: 128 MB Max Memory Used: 35 MB Init Duration: 77.92 ms
  -2026-12-14T12:36:08.290Z Processing message: I will be great yeah

## Problems I hit

- Permission error when adding the SQS trigger
- **Cause:** execution role was missing SQS permissions
- **Fix:** Open the function's execution role in IAM and attach AWSLambdaSQSQueueExecutionRoles.

## What I learned

- Lambda runs only when triggered, so I pay nothing while it sits idle
- Logs go to CloudWatch automatically
- The execution role should follow least privilege
- Lambda deletes a queue message only if the function succeeds; failures return it to the queue
- The queue's visibility timeout should be longer than the function's timeout
- [add your own]

## Cleanup

- Deleted the Function URL: [yes/no]
- Deleted the EventBridge schedule rule: [yes/no]
- Removed the SQS trigger or deleted the queue: [yes/no]

(Do not commit account IDs or ARNs that contain them.)
