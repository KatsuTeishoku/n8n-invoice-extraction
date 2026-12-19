# Security checklist

- Keep .env, data, local logs and backups out of Git. Commit only .env.example with non-secret defaults.
- Never export n8n credentials. Check staged files and test evidence before committing.
- No webhook is exposed. Require authentication and TLS before adding any webhook. The internal worker trusts its Docker networks. Do not publish its port or attach untrusted containers.
- Restrict access to the project folder and Docker account. Use disk encryption and a retention policy for the SQLite ledger, originals, CSV, workbook and backups.
- Accept only trusted files. OCR and model output can be wrong. Do not enable macros or automatic payment. Review values and spreadsheet formulas before import.
- Use synthetic records only in demo media. Check each frame for keys or personal information.
- Review pinned package updates periodically. Test on isolated data before upgrading.
