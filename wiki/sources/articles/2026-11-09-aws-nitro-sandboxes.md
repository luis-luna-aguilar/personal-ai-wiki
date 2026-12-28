---
title: 'Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2'
type: source
source_type: article
source_file: raw/articles/2026-11-09-aws-nitro-sandboxes.md
url: https://aws.amazon.com/about-aws/whats-new/2026/11/nitro-sandboxes-eks-ecs-ec2/
published: 2026-11-09
ingested: 2026-12-27
domains: [agents]
---

# Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2

AWS launches lightweight VMs that isolate each pod, task or agent on a shared EC2 instance.

## Influenced pages

- [AWS Nitro Sandboxes](../../tools/aws-nitro-sandboxes.md)
- [State of Agent infrastructure](../../state-of/agent-infrastructure.md)

## Key claims extracted

- Lightweight VMs managed by the Nitro Hypervisor, for EKS pods, ECS tasks or directly on EC2.
- One-line change to enable in EKS or ECS; Firecracker and Amazon Linux natively supported.
- Cryptographic attestation gates release of secrets; no additional charge.
