<# Stop Kafka and Zookeeper started with docker-compose #>
cd (Split-Path -Parent $MyInvocation.MyCommand.Path)
Write-Host "Stopping Kafka and Zookeeper via docker-compose..."
docker compose down
Write-Host "Stopped."
