# Troubleshooting and FAQ

| Symptom | Check and fix |
|---|---|
| No polls | Verify Project 1 health and the workflow publication. Run Start.cmd after Project 1 recreates its n8n container to restore the network link. |
| Build fails | Check Docker Desktop, registry access and available disk. If Debian removed a pinned package, review and retest the replacement before updating Dockerfile. |
| No model | Run docker compose exec model ollama list. Check connectivity for the initial pull. Confirm the model ID before changing the launcher. |
| Workbook locked | Close Excel and inspect docker compose logs worker. The pending job retries on the next poll. Use a copy for viewing. |
| Timeout | Check docker compose logs model and memory pressure. Allow warm-up. Check the queue before resubmitting. |
| Unsupported field | Use high contrast, straight pages and explicit currency, reference and tax. Inspect the original by archive name. |
| Duplicate | Compare vendor and reference and the SHA-256 hash with accepted records. A legitimate reference can recur in a new accounting year. |
| Corrupt file | Re-export the original as one complete image or a single-page PDF. |

## Can I edit the workbook?

The next commit regenerates it. Keep decisions in a separate review log. Back up the entire data directory while stopped.

## Why are there repeated HTTP requests?

A slow model can span several ticks. Multiple runs can see the same pending ID. Only its first successful commit writes a ledger row.

## Can I send records to an ERP automatically?

The included interface is CSV import. Test your destination mapping and approval process with a sandbox before enabling direct posting.
