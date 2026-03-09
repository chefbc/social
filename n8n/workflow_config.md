# n8n Workflow Configuration

This document describes the n8n workflows required for the Social Media Automation Hub.

## Workflow 1: Content Generation Trigger
**Trigger:** Webhook or Polling on `Idea` status `approved`.
**Nodes:**
1. **Webhook Node:** `POST /webhooks/idea-approved`
2. **HTTP Request Node:**
   - Method: `POST`
   - URL: `http://app:8000/content/generate/{{ $node["Webhook"].json["idea_id"] }}`
3. **Wait Node:** Wait for 5 minutes (or until generation completes).
4. **IF Node:** Check if `GeneratedContent` exists for the idea.

## Workflow 2: Multi-Platform Posting with Retries
**Trigger:** Manual button click in Dashboard or completion of Workflow 1.
**Nodes:**
1. **HTTP Request Node:**
   - Method: `POST`
   - URL: `http://app:8000/content/post/{{ $node["Input"].json["content_id"] }}`
2. **Split In Batches:** Process each platform result.
3. **IF Node:** Check if `status == "error"`.
4. **Wait Node:** Wait 1 hour for retry if failed.
5. **Loop:** Return to HTTP Request for specific platform (via plugin-specific endpoints if implemented).

## Docker Integration
n8n is integrated into the `docker-compose.yml` and can reach the FastAPI app at `http://app:8000`.
