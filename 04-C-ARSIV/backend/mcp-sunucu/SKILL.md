---
name: mcp-sunucu
description: MCP sunucusu yazma ve harici servis entegrasyonu (Stripe, Shopify, Redis). Yeni bir MCP sunucusu kurulacaksa veya harici bir API MCP'ye bağlanacaksa kullan.
---
# MCP Server Creation & Service Integration Skill

## Overview
Equips the agent to build Model Context Protocol (MCP) servers, define custom tool schemas, and integrate external payment or e-commerce APIs.

---

## Workflows & Capabilities

### 1. MCP Server Construction (FastMCP & TypeScript SDK)
- Define standard tool schemas (`name`, `description`, `inputSchema`).
- Implement resource handlers and prompt templates for custom agent tools.

### 2. Payment & Service Webhook Integrations
- Handle Stripe payment intent webhooks, signature verification, and idempotency headers.
- Implement Redis caching, pub/sub queues, and rate-limited API clients.
