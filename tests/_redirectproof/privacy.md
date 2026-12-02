# RedirectProof privacy policy

Updated 2 December 2026

RedirectProof is a PineStable app for checking saved Shopify redirects. The free version includes one free check per installation.

## Information the app uses

The app uses your Shopify installation and authentication information to connect to your store and keep each installation’s records separate. It reads the saved redirect paths you select and their destinations, makes requests to the storefront, and stores check results such as response status and redirect locations. Authentication tokens and saved check content are encrypted in app storage.

RedirectProof does not maintain a customer database. A URL or other operational content can still contain personal information if it was included in that content. Avoid putting customer details in redirect paths or support messages.

## How the information is used

We use installation records and check results to run the check, display its results, enforce the free allowance and prevent repeated processing. Shopify provides the store connection. Cloudflare hosts the app and its operational database.

The app’s aggregate usage telemetry contains daily event counts, not names, email addresses, shop domains or checked URLs. Internal installation records prevent an event from being counted twice. Visitor 404 collection is not part of this version.

## Retention and deletion

Check results normally expire 30 days after a check starts. If the app cannot confirm that a check belongs to the current installation, access to the report is paused and it may be retained beyond 30 days, with no fixed deletion date. An applicable, verified uninstall or store-erasure notification removes the held content. Customer erasure requests can also remove matching content.

Uninstall processing removes credentials and check content for the affected installation. Scheduled cleanup retries remaining operational deletion, with a target of 48 hours; a service outage or backlog can delay completion. Minimal records used to prevent duplicate processing or reuse of installation identifiers can remain. Opaque deletion records normally expire after 35 days and remain while cleanup is pending. Aggregate usage counters expire after 90 days.

When the app processes a verified customer data-request notification, it stores the result in encrypted form so the request can be answered. The result can include copies of operational content that matched the customer's details. It has no automatic expiry, and uninstalling the app does not remove it. A verified store-erasure notification removes it, and a later customer erasure request removes a stored result that matches that customer.

## Privacy requests

RedirectProof handles Shopify’s customer data-request, customer-erasure and store-erasure webhooks. It verifies the notification before processing it. Customer requests search held operational content for matching customer details; the app does not fetch a separate customer database. A data-request acknowledgment does not itself deliver an export to the customer. Contact us to arrange a response through the merchant’s approved privacy channel.

For a privacy question or request, email [redirectproof@agentmail.to](mailto:redirectproof@agentmail.to). Do not send passwords, access tokens, payment details or customer lists.
