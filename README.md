# 🔗 OIC Integration Patterns Library

> Oracle OIC / IBM APIC / IBM ESB Integration Pattern Templates  
> Built by [Tajudeen Jalaudin](https://github.com/Tajudeenj)

## Overview

A library of enterprise **integration patterns** used in Oracle OIC, IBM APIC, and IBM ESB — with a mock orchestration engine. Covers REST-to-REST, REST-to-SOAP bridging, scheduled sync, event-driven, and saga patterns. Built from 25 years of banking integration experience.

## Patterns Included

| Pattern | Use Cases |
|---------|-----------|
| REST_TO_REST | Core Banking API, Open Banking |
| REST_TO_SOAP | FIRCO, Legacy AML, Core Banking SOAP |
| SCHEDULED_SYNC | Biotime HR, FX rates, GL reconciliation |
| EVENT_DRIVEN | Kafka payments, KYC events |
| SAGA_PATTERN | Multi-bank transfer, Loan disbursement |

## Quick Start

```bash
git clone https://github.com/Tajudeenj/oic-integration-patterns.git
cd oic-integration-patterns
pip install -r requirements.txt
uvicorn main:app --reload --port 8005
```

## Sample Request

```json
POST /api/v1/integrations/run
{
  "pattern": "REST_TO_SOAP",
  "source_system": "Mobile Banking",
  "target_system": "FIRCO Trust",
  "payload": {"name": "John Doe", "amount": 50000}
}
```

## Related Skills

`Oracle OIC` `IBM APIC` `IBM ESB` `REST` `SOAP` `Kafka` `MQ Series` `Enterprise Integration`

---
*Part of the [Tajudeen Jalaudin](https://github.com/Tajudeenj) Banking Tech Portfolio*
