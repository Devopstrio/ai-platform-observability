resource "aws_cloudwatch_metric_alarm" "high_latency_alarm" {
  alarm_name          = "ai-platform-high-latency-warning"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "P99LatencyMs"
  namespace           = "Devopstrio/AIPlatformObservability"
  period              = 60
  statistic           = "Average"
  threshold           = 300
  alarm_description   = "Alarm when p99 LLM inference latency exceeds SLA threshold"
}
