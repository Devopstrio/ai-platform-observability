output "role_arn" {
  value       = aws_iam_role.ai_platform_observability_role.arn
  description = "IAM Role ARN"
}
