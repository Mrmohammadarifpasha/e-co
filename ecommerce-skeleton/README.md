# Mini E-commerce Microservices (Docker Compose skeleton)

This repository contains a minimal skeleton of a microservices-based e-commerce application using Docker Compose.
Each service is intentionally tiny so you can focus on wiring, building, and extending the architecture.

## Services
- `user-service` (Flask)
- `product-service` (Flask)
- `order-service` (Flask)
- `payment-service` (Flask)
- `frontend` (static HTML served by nginx)
- `mongodb` (for user/product demos)
- `mysql` (for order/payment demos)

## Quick start (local)
1. Install Docker and Docker Compose.
2. From this repo root run:
   ```bash
   docker-compose build
   docker-compose up
   ```
3. Open the frontend at http://localhost:3000 and service health endpoints:
   - http://localhost:5001/health (user)
   - http://localhost:5002/health (product)
   - http://localhost:5003/health (order)
   - http://localhost:5004/health (payment)

## Next steps / suggestions
- Add actual DB connections (MongoDB, MySQL) and environment configuration.
- Add an API Gateway (nginx, traefik, or Kong).
- Implement authentication (JWT) in user-service and propagate auth to other services.
- Add message queue (RabbitMQ / Kafka) for async order processing.
- Add CI/CD pipeline, tests, monitoring (Prometheus + Grafana), and observability traces.

