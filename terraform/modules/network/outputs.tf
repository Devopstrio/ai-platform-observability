output "vpc_id" {
  value       = aws_vpc.ai_platform_observability_vpc.id
  description = "Provisioned VPC ID"
}
