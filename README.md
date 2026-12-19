# Project 8 | Invoice and receipt extraction

Version 1.0.1. A local accounts-payable staging workflow. No paid API, Gemini account or cloud upload required. Review entries before importing them. This project writes an Excel workbook and an ERP import CSV. It does not post to a live ERP or synchronize with Google Sheets.

## Install first

Use Windows 11, Docker Desktop with Linux containers and Project 1 running its n8n container named n8n. The tested n8n version is 3.5.8. Check https://localhost:8443/healthz using the local certificate. Reserve the workflow ID Invoice8Local001 for this project. Internet access is needed for the initial image, packages and model. No host Python is needed except for tests.

| Item | Tested specification | Additional cost |
|---|---|---|
| Existing computer | Windows 11, Core i7-11800H | $0 |
| Container stack | Docker Desktop personal use, self-hosted n8n 3.5.8 | $0 |
| Worker 1.0.0 | Python 3.12, Tesseract 5.5.0, Poppler 25.03.0 | $0 |
| Local inference | Ollama 0.40.22, Qwen2.5 3B 357c53fb659c, 1.9 GB | $0 |
| Spreadsheet | openpyxl 3.1.5, Pillow 11.3.0 | $0 |

Assumes eligible personal use and existing hardware. Electricity, internet, and any external accounting package are separate.

## Windows 11 startup

Both launchers reload the shared n8n container. Wait for other jobs to finish. Start publishes the current workflow draft if already imported. Review any edits first.

```powershell
# From the folder containing this README
if (!(Test-Path .env)) { Copy-Item .env.example .env }
.\Start.cmd
docker compose ps
docker compose logs --tail 10 worker
```

Open https://localhost:8443/workflow/Invoice8Local001 and check for successful POST /next requests in the worker logs. Allow time for the first schedule. After the inbox drains run `.\Stop.cmd` to unpublish and stop Project 8. This preserves the database, workflow and model. Start Project 1 first on subsequent boots.

## Process a document

1. Move a complete PNG, JPEG or one-page PDF into data/inbox. Use a unique filename. Maximum 12 MB, 25 megapixels and 5,000 recognized characters. English printed text works best.
2. Include an invoice or receipt heading, vendor, reference, YYYY-MM-DD date, currency code (PHP, USD, GBP or EUR), subtotal, tax and total. Use a decimal point without thousands separators. Include zero tax explicitly.
3. Inspect a **copy** of data/Invoices.xlsx. The Accepted and Exceptions sheets are full snapshots. The archive column points to the original under data/archive. Record review decisions outside the generated files.
4. Check Exceptions.csv for each reason. Correct and rescan a rejected document. A previous exception remains as history. Investigate duplicates before resubmitting.
5. Filter out TEST records and previously imported references. Map approved rows of data/Accepted.csv to your ERP's vendor, reference, date, currency and amount fields. Import identifiers as text. For Google Sheets, import the reviewed CSV only if cloud sharing is permitted.

![Node order](docs/diagrams/workflow.png)

Every 20 seconds or on manual execution, n8n requests one job. Poppler rasterizes PDFs. Tesseract reads the page and Ollama returns schema-constrained JSON. An exact first-line heading supplies the type. Checks look for OCR support, valid dates, amounts, subtotal plus tax, and prior accepted hashes or vendor/reference pairs. n8n branches on the result. SQLite holds a pending job across retries. The final request archives the file and rebuilds the exports. The worker processes one request at a time.

## Local verification

On 15 December 2026 in Manila, five synthetic files took 174.2 seconds including startup and polling. The invoice PNG and receipt PDF both yielded PHP 112.00. A PHP 129.00 mismatch, duplicate and unreadable image reached review. The test checked CSV fields and workbook membership. The first trial missed the receipt type. The heading fix passed the [repeat run](test-evidence/20261215-205355.txt). These fixtures do not measure accuracy on real invoices. Warm-up and polling can dominate latency.

Run only with a disposable ledger and empty inbox. The test adds five records. Stop first and move any existing data folder to a private backup outside the repository before starting a fresh test instance.

```powershell
py -3.11 -m pip install Pillow==11.3.0
py -3.11 scripts/verify.py
```

See [security](SECURITY.md), [troubleshooting](docs/TROUBLESHOOTING.md) and the evidence-based [demo replay](demo/Replay.mp4). Complex layouts, discounts, negative totals and multiple pages require review. OCR support cannot prove that an amount was assigned to the right field.
