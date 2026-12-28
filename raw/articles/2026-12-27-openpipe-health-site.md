---
title: 'Openpipe Health website'
type: article
publisher: openpipe.health
url: https://openpipe.health
---

# Openpipe Health website

# One connection to healthcare for any AI agent.

Search US hospitals, clinicians, owners and finances, or plug in your own agent. Built from 1.08 billion public records.

+1 signal

ONC · Gulf PinesEHR vendor changed

IRS · Gulf PinesNew CIO listed

Gulf Pines Health

Houston, TX Example

IntentEHR integration

Signal

3/3

ActionContact the CIO

CMS · LakeshoreExpenses rose

IRS · LakeshoreMargin fell to 1%

Lakeshore Medical

Chicago, IL Example

IntentCost reduction

Signal

2/3

ActionShow the CFO savings

CMS · Blue RidgeNew hospital owner

IRS · Blue RidgeNew CEO listed

Blue Ridge Medical

Asheville, NC Example

IntentVendor review

Signal

3/3

ActionMeet the new CEO

Try for free  Get started

+1

Welcome to Openpipe

Free healthcare data and an open-source pipeline.

5,000 credits

←→ Move Space Jump Hold left or right to move · Tap to jump

## Claim your 5,000 credits

Verify your email to get your API key. Play again when your balance reaches zero.

Run your first query ↗ Manage API keys →

## Ask the healthcare market a question.

CMS publishes hospital names in enrollment files and bed counts in cost reports. We match them by CMS Certification Number. You can run the same pipeline on your machine.

Which Texas hospitals reported the most beds?

TexasBeds, highest first5 hospitals

| HOSPITAL | CITY | CMS NUMBER | BEDS | FISCAL YEAR END

| Methodist Hospital | San Antonio | 450388 | 1,863 beds | June 30, 2025

| Memorial Hermann Hospital System | Houston | 450184 | 1,433 beds | June 30, 2025

| Baptist Medical Center | San Antonio | 450058 | 1,137 beds | June 30, 2025

| Memorial Hermann Texas Medical Center | Houston | 450068 | 1,136 beds | June 30, 2025

| Houston Methodist Hospital | Houston | 450358 | 1,000 beds | December 31, 2024

Source files and versions ↗Download hospitals.parquet  View the SQL

```
SELECT name, city, beds, fiscal_year_end, ccn
FROM read_parquet('https://data.openpipe.health/releases/be04a3bd19815ca5b1c860b800a9264a03809f4d136ff6dba57b81321e5914bb/hospitals.parquet')
WHERE state = 'TX' AND beds IS NOT NULL
ORDER BY beds DESC, ccn
LIMIT 5;
```

Run in DuckDB without an API key.

### Check the numbers

Look up each column and see how a hospital connects to its owners, clinicians and health system.

Read the data dictionary →

### Build a custom report

Filter by state or bed count, choose your columns and download a CSV.

Open the report builder →

### Ask your AI assistant

Connect your assistant through MCP or copy a starter prompt to run this query locally.

Get the prompt →

## Built for the way your team sells into care.

Start with a question from your team. Choose your market to see which public records can answer it.

### Find surgeons by procedure volume.

Start with a procedure code, rank clinicians by Medicare volume and look up their hospital affiliations.

- Medicare Part B services by clinician
- National Provider Identifier (NPI) and specialty
- Hospital affiliations by NPI Explore medical devices

Which Ohio surgeons billed Medicare for the most knee replacements?

Procedure volumes↗Filter by procedure code 27447. Clinician directory↗Match each NPI to a name, specialty and location. Facility affiliations↗See which hospitals each clinician works with.

### Map prescribing by specialty.

Compare Medicare Part D prescribing across a territory using claims by drug and prescriber.

- Brand and generic drug names
- Annual claims by prescriber
- Specialty and practice location Explore pharma and biotech

Which Texas cardiologists had the most Part D claims for apixaban?

Prescriptions by drug↗Find claims for a generic drug by NPI. Prescriber totals↗Compare with the prescriber’s overall Part D volume. Clinician directory↗Filter by state and specialty.

### Find hospitals by EHR vendor.

Check which products hospitals reported to CMS. Match those records to bed counts and health systems.

- EHR vendors and reporting years
- Hospital size and location
- Health system affiliations Explore health IT

Which California hospitals with at least 300 beds reported using Epic?

EHR reports↗Check the vendor and reporting year. Hospital records↗Filter by state and reported beds. Health systems↗Find other hospitals in the same system.

### Compare nursing home staffing.

Look at staffing hours per resident day across facilities. Compare quarters to see where hours changed.

- Staffing hours by role
- Occupancy and nurse turnover
- Chain ownership and size Explore staffing and services

Where did nursing hours per resident day fall in the last reported quarter?

Quarterly staffing↗Compare payroll hours across reporting periods. Facility profiles↗Check occupancy, location and turnover. Chain profiles↗Compare facilities with the rest of their chain.

1.08Bpublic records in 150 tables. See manifest ↗

6,228hospital records, excluding separately certified units

9.5Mprovider and organization NPIs

2.30Mclinician and facility affiliations

## Follow each record back to its source.

Our open-source pipeline connects clinicians, practices and insurers across 150 tables. Explore Marketplace networks or check each file’s source and checksum in the release manifest.

### Signals

9 types

Track ownership changes, Medicare enrollment and penalties.

CMS · HHS Office of Inspector General

### Volumes

Medicare

Compare procedures and prescriptions by clinician, code and year.

Medicare Part B · Part D

### People

NPI

Find clinicians by specialty and link them to the facilities where they work.

NPPES · CMS clinician affiliations

### Organizations

CCN

Connect hospitals to cost reports, owners and health systems.

CMS enrollment · Medicare cost reports

Browse the datasets →View columns and joins →Read the limitations →

## Build your own warehouse.

We connect public records so you don’t have to scrape CMS. Start with the MIT-licensed pipeline and join hospital enrollments, cost reports and ownership records in DuckDB.

View the pipeline on GitHub ↗

CMS → DuckDB

```
git clone https://github.com/Healthcare-AI-Guy/openpipe-health-data-pipeline.git
cd openpipe-health-data-pipeline
bun install --frozen-lockfile
bun run build --only hospitals
```

Output.data/openpipe.duckdb

Requires Git, Bun and curl. Use bun run snapshot for the full published release.

## Use the tables directly.

Download the weekly Parquet release without an account, or use our hosted API and MCP server with a free key.

|  | Public downloads | API and MCP

| Best for | Exploring a whole dataset or repeating a study | Looking up records in an app or AI assistant

| Access | Free, no account needed | Free account with 5,000 credits a month

| Format | Parquet files with a release manifest | JSON responses or MCP tool results

| First step | Download a table → | REST API → MCP →

## Help improve the data.

If a hospital changed owners or a clinician appears twice, show us the public record. We can check the source together on GitHub.

Join the discussion on GitHub ↗

### Report a data issue ↗

Include the table, release and public record ID.

### Suggest a source ↗

Share the publisher’s link and the question it would help answer.

### Ask a question ↗

Get help choosing a table or joining two datasets.

### Share your work ↗

Post a query or tool someone else can use.

## Questions about open access.

Is Openpipe open source?

The data pipeline is open source under MIT. You can inspect the SQL, change the joins and build your own warehouse. The hosted application stays private.

Can I use the data without an account?

Yes. Run the pipeline locally or download the Parquet files. The dashboard, REST API and MCP server require a free account.

Which terms apply to the data?

Each source has its own terms. The release manifest links to the original publishers so you can check their requirements.

How do I reproduce a result?

Save the SQL and the release ID. Run bun run snapshot --release <id> to download that version and verify each checksum. Rebuilding from the publishers can give different results if they update their files.

Can I use my own AI assistant?

Yes. Follow the MCP setup guide for assistants that support bearer tokens. Keep your API key out of chat.

## Start with the public data.

All resources

### Download a table or the whole release

Parquet files · No account required

hospitals.parquetccn450388citySan Antoniobeds1,863

### Look up a field in the data dictionary

Definitions · Join keys · Limitations

## Build your first report.

Choose a dataset and map its fields to the columns you need.

Build a report
