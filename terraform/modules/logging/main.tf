resource "aws_cloudwatch_log_group" "ai_platform_observability_log_group" {
  name              = "/aws/ai-platform-observability/ai-platform-observability"
  retention_in_days = 30
}
