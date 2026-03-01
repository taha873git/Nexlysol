# NexlySol Monorepo

## How to run locally
`docker-compose up -d`

## How to build containers
`docker-compose build`

## Services Map
- **web**: Next.js Admin & Customer UI (Port 3000)
- **core-service**: Main backend API (Port 8001)
- **gateway-service**: OpenAI-compatible gateway (Port 8002)
- **provisioning-service**: Resource provisioning (Port 8003)
- **automation-service**: Background jobs/automation (Port 8004)
- **erp-service**: ERP integration replica (Port 8005)
