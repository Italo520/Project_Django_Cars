terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "4.51.0"
    }
  }
}

provider "google" {
  project = var.gcp_project_id
  region  = var.gcp_region
}

resource "google_container_cluster" "primary" {
  name     = "${var.gcp_project_id}-gke-cluster"
  location = var.gcp_region

  initial_node_count = 1

  node_config {
    machine_type = "n1-standard-1"
    oauth_scopes = [
      "https://www.googleapis.com/auth/cloud-platform"
    ]
  }
}

resource "google_sql_database_instance" "main" {
  name             = "${var.gcp_project_id}-db-instance"
  database_version = "POSTGRES_13"
  region           = var.gcp_region

  settings {
    tier = "db-f1-micro"
  }
}

resource "google_sql_database" "default" {
  instance = google_sql_database_instance.main.name
  name     = var.db_name
}

resource "google_sql_user" "default" {
  instance = google_sql_database_instance.main.name
  name     = var.db_user
  password = var.db_password
}

resource "google_storage_bucket" "media" {
  name     = "${var.gcp_project_id}-media-bucket"
  location = var.gcp_region
  uniform_bucket_level_access = true
}
