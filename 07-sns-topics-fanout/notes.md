# 07: Amazon SNS Topics and Fan-out

**Date:** [6-12-2026]
**Region:** [e.g. eu-west-1]

## Goal

Understand publish/subscribe messaging and how one message can reach many destinations.

## What I did

### Part A: Email notification

1. Created a Standard topic named `my-first-topic`
2. Added an Email subscription and confirmed it from my inbox
3. Published a test message
4. Received the email: [yes/no]

### Part B: Fan-out to SQS

1. Created two queues: `queue-a` and `queue-b`
2. Subscribed both to `my-first-topic`
3. Published one message
4. Polled both queues: [each queue had its own copy: yes/no]

## Key concepts

- **Topic:** the channel messages are published to
- **Subscription:** a destination attached to a topic (email, SMS, HTTP/S, Lambda, SQS)
- **Fan-out:** one published message delivered to many subscribers
- **Filtering:** subscribers can receive only messages that match a filter policy

## Problems I hit

- messages didn't reach the queue because the queue access policy didn't allow SNS
- **Fix:** Enable the queue access policy to allow.

## What I learned

- SQS holds a message for one consumer; SNS delivers a copy to every subscriber
- Combining SNS with SQS lets each system process the same event independently
- [add your own]

## Cleanup

Deleted topic, subscriptions and queues: [yes/no]
(Do not commit your email address or account ID.)

## Screenshot

![alt text](sns.png)
