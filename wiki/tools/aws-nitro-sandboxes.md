---
title: AWS Nitro Sandboxes
type: tool
domains: [agents]
subcategory: agent-sandbox-infra
tags: [closed-source]
as_of: 2026-11-09
sources: [2026-11-09-aws-nitro-sandboxes]
---

# AWS Nitro Sandboxes

Lightweight virtual machines managed by the AWS Nitro Hypervisor, giving each container or agent its own hardware-isolated VM while several share one EC2 instance.

## Current status (as of 2026-11-09)

- Works with Amazon EKS pods and ECS tasks, or directly on EC2 with your own image, orchestration and virtual machine monitor; Firecracker and Amazon Linux are natively supported.
- Enabling it in EKS or ECS is a one-line change; Pod Identity, VPC networking, storage and CloudWatch keep working.
- Cryptographic attestation releases secrets only to sandboxes that prove their integrity.
- Available on most Nitro-based instances in all commercial regions at no additional charge.
- Aimed at running model-written code and untrusted, multi-tenant or regulated workloads.

## Weaknesses / caveats

- Isolation, performance and cost claims are AWS's own.

## Related

- [State of Agent infrastructure](../state-of/agent-infrastructure.md)

## Recent changes

- [2026-11-09] Launched.

## Sources
- [Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2](../sources/articles/2026-11-09-aws-nitro-sandboxes.md)
