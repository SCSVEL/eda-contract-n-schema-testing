<# Start Kafka and Zookeeper using docker-compose #>
cd (Split-Path -Parent $MyInvocation.MyCommand.Path)
Write-Host "Starting Kafka and Zookeeper via docker-compose..."
docker compose up -d
Write-Host "Started. Use 'docker compose ps' to check services."
