
# Step 1: Run Python API extraction
Write-Host "Starting API extraction..."

python ingestion/api_extraction.py

if ($LASTEXITCODE -ne 0) {
    Write-Host "API extraction failed!"
    exit 1
}

# Step 2: Upload JSON files to Databricks
Write-Host "Uploading files to Databricks..."

$volume = "dbfs:/Volumes/workspace/ecommerce/raw_data"

databricks fs cp .\data\raw\products.json "$volume/products.json" --overwrite --profile ecommerce
if ($LASTEXITCODE -ne 0) { exit 1 }

databricks fs cp .\data\raw\users.json "$volume/users.json" --overwrite --profile ecommerce
if ($LASTEXITCODE -ne 0) { exit 1 }

databricks fs cp .\data\raw\carts.json "$volume/carts.json" --overwrite --profile ecommerce
if ($LASTEXITCODE -ne 0) { exit 1 }

Write-Host "All files uploaded successfully!"
