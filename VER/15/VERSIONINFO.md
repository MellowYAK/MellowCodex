# Stage 15 — Global Authorization & Self-Development Architecture

Status: IN_PROGRESS  
Release: 0.32.0rc43  
Branch: feature/supervisor-v2  
Date: 2026-12-09

## Objective

Use the existing protected OwnerBroker as the single policy authority. Separate
Owner, Development, Runtime, Automation and Identity, reuse valid policy
without repeated confirmations, and connect Simple Supervisor and maintenance
without introducing a parallel permission store.

## Implemented

- `hub/central_authorization.py`: closed authority/action registry and exact
  broker-bound decisions.
- Global and per-chat tier, TTL, revocation and audit remain in OwnerBroker.
- FULL is reusable; ASK remains exact one-use; SAFE remains read-only.
- Owner policy changes, broker install and protected maintenance installation
  cannot be requested through the unprivileged adapter.
- Owner permission status exposes a read-only domain projection.
- SelfDevelop records an installed-broker Development decision while retaining
  the existing bounded review fallback when OwnerBroker is absent.
- Simple Supervisor connect and activate use Automation policy. Exact URL
  parsing, local browser observation, reviewer separation, target revalidation,
  durable open reservation and binding verification are unchanged.
- `user_confirmed` remains request intent and is never treated as owner
  identity or conversation identity.

## Identity boundary

Automation authorization does not prove identity. Binding succeeds only after
the exact expected conversation URL is observed in the internal browser and the
existing bridge confirms the same URL and local chat. Conflicting identities,
multiple exact tabs, load/login errors and changed selected targets remain
fail-closed.

## Verification and deployment

Source integration complete. Focused tests, build, Guard deployment, installed
version readback and live Stage 14 continuation evidence will be appended below
before DEVELOPMENT_COMPLETE is claimed.

## Customer acceptance

Not yet claimed. Stage 14 live Simple Supervisor end-to-end acceptance resumes
after the Stage 15 release is active.
