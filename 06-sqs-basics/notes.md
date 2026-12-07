# 06: Amazon SQS Basics

**Date:** [6-12-2026]
**Region:** [e.g. eu-west-1]

## Goal

Understand how message queues work by creating a queue and sending, receiving and deleting messages.

## What I did

1. Created a Standard queue named `my-first-queue`
2. Sent a message with the body `Order #1001`
3. Polled the queue and read the message
4. Deleted the message after reading
5. Repeated, but this time did not delete it, to test the visibility timeout

## Steps

Practice: create and use a queue

1. Console → search SQS → Create queue
2. Type: Standard, name: my-first-queue → Create queue
3. Click Send and receive messages
4. Type a message body like Order #1001 → Send message
5. Click Poll for messages → open the message to read it
6. Delete the message after reading to see the full cycle

## Key concepts

- **Producer / Consumer:** the sender and the receiver of messages
- **Standard vs FIFO:** Standard has best-effort ordering and may deliver duplicates; FIFO keeps strict order
- **Visibility timeout:** a message is hidden from other consumers while one is processing it (default 30s)
- **Dead-letter queue (DLQ):** catches messages that keep failing
- **Long polling:** waits for messages instead of repeatedly polling an empty queue
- **Retention:** messages stay for 4 days by default (max 14)

## Experiment: visibility timeout

- Polled a message and did not delete it
- Waited [30 seconds]
- Polled again: [what happened, e.g. the same message reappeared]
- **Conclusion:** [what this tells me about how SQS handles failed processing]

## Problems I hit

- NO PROBLEM FACED.

## What I learned

- A queue lets the sender and receiver work at different speeds
- A message is only removed when the consumer explicitly deletes it
- [add your own]

## Cleanup

Deleted the queue after practice: [yes/no]

## Screenshots

![Create Simple Queue Service](sqs.png) ![SQS](sqs1.png)
