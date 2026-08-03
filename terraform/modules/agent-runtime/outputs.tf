output "cluster_id" {
  value       = aws_ecs_cluster.ai_platform_observability_cluster.id
  description = "ECS Cluster ID"
}
