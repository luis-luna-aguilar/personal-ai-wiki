---
title: 'Enterprise Frontier Safeguards'
type: article
publisher: platform.claude.com
url: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview
---

-

# Enterprise Frontier Safeguards

Zero Data Retention (ZDR) for eligible organizations that use Claude’s most capable models, with Sealed Safety Data in your own cloud account.



Enterprise Frontier Safeguards is in beta. It’s available under your agreement with Anthropic, such as the Internal use only terms, the Commercial Terms of Service, and the Service Specific Terms.

Enterprise Frontier Safeguards (EFS) is Zero Data Retention (ZDR) for eligible organizations that use Claude’s most capable models, such as Claude Fable 5.2. Anthropic doesn’t retain your prompts and responses. Sealed Safety Data is written to storage that you own. EFS requires your own bucket. A workspace on Anthropic-managed storage isn’t on EFS, because Anthropic stores encrypted copies of that workspace’s prompts and responses.

Use EFS when you want Claude’s most capable models but need to keep your Sealed Safety Data in your own cloud account. With EFS, people at your organization, not reviewers at Anthropic, review Safety Cases. EFS includes both:

- Customer-owned storage: A bucket that receives your Sealed Safety Data (prompts, responses, and model reasoning, encrypted in Anthropic’s format). Your team can’t read Sealed Safety Data, even in your own bucket.

- Your team reviews Safety Cases: Anthropic Human Review is always off, so your own team reviews flagged cases that automated safety monitoring finds.

Claude Opus 5.6 requires 30-day data retention unless your organization qualifies to use it with ZDR. If you’re eligible for EFS, you can use EFS for this model. With a Legacy ZDR arrangement, you might not need to. Check whether you can use Claude Opus 5.6 under Legacy ZDR.

Amazon Bedrock differs. There, EFS might not write this model’s data to your bucket, and eligible customers can qualify for ZDR on this model without one.

Claude Models on Google Cloud (Google managed) also differs. There, EFS might not write Claude Opus 5.6 data to your bucket, and eligible customers can qualify for ZDR on this model without a bucket. Even if you have a bucket, ask your Anthropic account team to confirm ZDR for this model before you rely on it.

Anthropic doesn’t charge for EFS, and EFS doesn’t change model behavior, API pricing, or rate limits. Your cloud provider bills you for your storage as usual, including reads, writes, and data egress.

EFS covers requests to the Messages API in a workspace configured for EFS regardless of model. It does not cover data that Claude Platform features store for their own use, even within a Messages API request. Examples are code execution containers, Files API uploads, Batch API results, and Claude Managed Agents sessions. See Data and retention in the FAQ.



EFS is not a HIPAA-eligible service and is not covered under your Business Associate Agreement (BAA). Do not send protected health information (PHI) to a workspace that uses EFS.

## Get access

On Claude Platform, accepting the terms gives access to EFS only to organizations that don’t process protected health information (PHI). A Business Associate Agreement (BAA) with Anthropic doesn’t change that. With one, EFS is not currently available on Claude Models on Google Cloud (Google managed) or Amazon Bedrock.

If your company has both a Business Associate Agreement (BAA) with Anthropic and Legacy Zero Data Retention (ZDR), use EFS in a new organization. Don’t confirm that your current organization is free of PHI, either in the Verification Portal or through your account team.

To get EFS for your organization’s own use, follow these steps:

- If the Programs page in the Claude Console doesn’t show Enterprise Frontier Safeguards, apply for Enterprise Frontier Safeguards.

- Once Anthropic confirms that your organization is eligible, an Organization Admin accepts the terms from the Programs page in the Claude Console.

- To set up EFS, follow the EFS setup guide for your platform.

On Claude Models on Google Cloud (Google managed), you get access through your Anthropic account team.

On Amazon Bedrock, you get access through AWS. See Enterprise Frontier Safeguards on Amazon Bedrock.

To offer EFS to your own customers, start with Offer Enterprise Frontier Safeguards to your customers.

## On Claude Platform, EFS applies to a whole workspace

Once EFS takes effect for a workspace, it applies to every request to every model in that workspace, including models that don’t require data retention.

To use EFS for only some traffic, use separate workspaces. The Developer API key or workspace ID that you send determines which workspace a request uses. A new workspace leaves your existing workspaces and their Developer API keys as they are.

## Enterprise Data Controls

On Claude Platform, accepting the EFS and Enterprise Data Controls terms gives you both. With Enterprise Data Controls, you can use a customer-managed key or turn off Anthropic Human Review on Anthropic-managed storage. Either one can turn on Access Transparency.

## See also



Set up customer-owned storage

Keep your Sealed Safety Data in storage in your own cloud account.



Review Safety Cases

Receive, investigate, and respond to the Safety Cases that Anthropic sends.



Use a customer-managed key

Encrypt your data using a key you hold in your own key management service, with EFS or with Anthropic-managed storage.



Use the Cyber Verification Program

Find where the program works with EFS, and what it needs.

## Next steps



Setup guide

Get access and set up EFS on the platform you use.



Enterprise Frontier Safeguards FAQ

Answers to common questions about EFS.

Was this page helpful?


Discuss with ClaudeOpen as MarkdownShare pageLink copied

-

-

-

-

-

###

-

-

-

-

-

-

-

-

-

###

-

-

###

-

-

-

-

-

-

-

-

###

-

-

-

-

-

-

-

-

-

-

###

-

-

-

-

###

-

-

-

-

-
