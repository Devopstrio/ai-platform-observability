output "log_group_arn" {
  value       = aws_cloudwatch_log_group.ai_platform_observability_log_group.arn
  description = "Log Group ARN"
}
