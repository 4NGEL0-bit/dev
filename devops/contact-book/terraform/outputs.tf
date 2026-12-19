# outputs.tf — What to show after deployment

output "instance_id" {
  description = "ID of the EC2 instance"
  value       = aws_instance.app_server.id
}

output "instance_public_ip" {
  description = "Public IP of the EC2 instance"
  value       = aws_instance.app_server.public_ip
}

output "app_url" {
  description = "URL to access the Contact Book app"
  value       = "http://${aws_instance.app_server.public_ip}:3000"
}

output "ssh_command" {
  description = "Command to SSH into the server"
  value       = "ssh -i contact-book-key.pem ec2-user@${aws_instance.app_server.public_ip}"
}