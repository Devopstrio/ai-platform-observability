output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.high_latency_alarm.arn
  description = "CloudWatch Alarm ARN"
}
