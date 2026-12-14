# 09: CloudWatch Alarm (EC2 High CPU)

**Date:** [14-12-2026]
**Region:** [e.g. eu-west-1]

## Goal

Monitor my EC2 instance with CloudWatch and get an email alert when CPU usage gets too high.

## What I did

### Part A: View metrics

1. Opened CloudWatch → Metrics → All metrics → EC2 → Per-Instance Metrics
2. Graphed `CPUUtilization` and `NetworkIn` for my instance
3. Reloaded my website a few times and watched the network graph: [what changed]

### Part B: Create the alarm

1. Created an alarm named `ec2-high-cpu`
2. Notification sent to my SNS topic `my-first-topic`

## Alarm settings

| Setting             | Value                |
| ------------------- | -------------------- |
| Metric              | EC2 → CPUUtilization |
| Statistic           | Average              |
| Period              | 5 minutes            |
| Condition           | Greater than 70      |
| Datapoints to alarm | [e.g. 1 out of 1]    |
| Notification        | SNS topic (email)    |

## Load test

Command used on the instance:

```bash
# Generate CPU load (Ctrl+C to stop)
yes > /dev/null
```

| Observation                              | Result                            |
| ---------------------------------------- | --------------------------------- |
| CPU reached about                        | [e.g. 100%]                       |
| Alarm state changed to ALARM after       | [e.g. about 6 minutes]            |
| Email alert arrived after                | [e.g. about 1 minute after ALARM] |
| Alarm returned to OK after stopping load | [yes/no, after how long]          |

## Key concepts

- **Metric:** a number tracked over time (CPU, network, queue length)
- **Namespace:** a group of metrics, e.g. `AWS/EC2`
- **Alarm states:** OK, ALARM, INSUFFICIENT_DATA
- **Period:** how long each data point covers
- **Log group / stream:** where logs are stored, one stream per source
- **Retention:** logs are kept forever by default, so set a limit to control cost
- EC2 does **not** send memory or disk metrics by default, which needs the CloudWatch Agent

## Problems I hit

- Alarm stayed in INSUFFICIENT_DATA at first
- **Cause:** Not enough data points yet, or wrong metric selected.

## What I learned

- Basic EC2 metrics arrive every 5 minutes, so alarms are not instant
- CloudWatch watches numbers and logs, while EventBridge reacts to events
- SNS is how alarms reach me, so it connects to my earlier practice
- [add your own]

## Cleanup

- Stopped the `yes` command: [yes/no]
- Deleted the alarm: [yes/no]
- Stopped or terminated the instance: [yes/no]

(Do not commit your email address or account ID.)
