output "gke_cluster_name" {
  description = "The name of the GKE cluster."
  value       = google_container_cluster.primary.name
}

output "sql_instance_connection_name" {
  description = "The connection name of the SQL instance."
  value       = google_sql_database_instance.main.connection_name
}
