# IBM Cloud Object Storage Setup (Step 4)

You need a free IBM Cloud account (https://cloud.ibm.com). Take a screenshot at each numbered step for your PPT.

## 1. Create the storage service
1. Log in to IBM Cloud, click **Catalog**.
2. Search **Object Storage**, open it, choose the **Lite (free)** plan, click **Create**.

## 2. Create a bucket
1. Open your Object Storage instance, click **Create bucket** > **Customize your bucket**.
2. Give it a unique name, e.g. `qr-scan-results-yourname123`.
3. Resiliency: **Regional**, pick a location (e.g. `us-south` or `eu-gb`). Click **Create bucket**.
4. Note the bucket name and its region.

## 3. Create service credentials
1. In the instance, open **Service credentials** > **New credential**.
2. Name it `qr-tool`, role **Writer**, click **Add**.
3. Expand the credential and copy: `apikey` and `resource_instance_id`.

## 4. Find your endpoint
1. Open the bucket > **Configuration** > **Endpoints**.
2. Copy the **Public** endpoint, e.g. `https://s3.us-south.cloud-object-storage.appdomain.cloud`.

## 5. Set environment variables

**Windows (Command Prompt)**
```
set COS_API_KEY=your_apikey
set COS_INSTANCE_CRN=your_resource_instance_id
set COS_ENDPOINT=https://s3.us-south.cloud-object-storage.appdomain.cloud
set COS_BUCKET=qr-scan-results-yourname123
```

**Mac / Linux**
```
export COS_API_KEY=your_apikey
export COS_INSTANCE_CRN=your_resource_instance_id
export COS_ENDPOINT=https://s3.us-south.cloud-object-storage.appdomain.cloud
export COS_BUCKET=qr-scan-results-yourname123
```

## 6. Run and verify
```
python qr_safety_checker.py sample_qr_codes/dangerous_phishing.png --cloud
```
You should see `[cloud] Saved to IBM Cloud Object Storage as scan_...json`.
Then open your bucket in IBM Cloud and screenshot the uploaded file.

## Troubleshooting
- **Missing environment variables**: set them in the same terminal window you run the script from.
- **Access denied / 403**: the credential role must be Writer, and the endpoint region must match the bucket region.
- **Never commit your API key to GitHub.**
