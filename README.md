# Shopify ZIP Code-Based Product Pricing Engine

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Next.js](https://img.shields.io/badge/Next.js-14+-black.svg)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/)

## 🎯 Project Overview

A production-grade Shopify application that enables customers to see location-specific product pricing based on their ZIP code in real-time.

### Business Objective
Enable customers on a Shopify store to enter their ZIP code and see location-specific pricing for products dynamically.

### User Flow
1. Customer opens product page on Shopify
2. Customer enters their ZIP code
3. Backend API calculates location-specific price
4. Price updates dynamically on the page
5. Customer can compare prices for multiple ZIP codes

## 🏗️ Architecture

This project follows **Clean Architecture** principles with clear separation of concerns:

```
┌─────────────────┐      ┌─────────────────┐
│  Shopify Store  │ ───▶ │   Next.js App   │
│   (Liquid UI)   │      │   (Client UI)   │
└─────────────────┘      └────────┬────────┘
                                  │ REST API
                                  ▼
                         ┌─────────────────┐
                         │  FastAPI Server │
                         │  (Python 3.11+) │
                         └────────┬────────┘
                                  │
                         ┌────────▼────────┐
                         │ Pricing Engine  │
                         │ (Business Logic)│
                         └─────────────────┘
```

## 📁 Project Structure

```
shopify-pricing-engine/
├── client/                 # Next.js TypeScript Frontend
├── server/                 # Python FastAPI Backend
├── docs/                   # Comprehensive Documentation
├── docker-compose.yml      # Multi-service orchestration
└── README.md              # This file
```

## 🚀 Tech Stack

### Backend (Server)
- **Language**: Python 3.11+
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Validation**: Pydantic v2
- **Testing**: pytest, pytest-asyncio
- **Logging**: Structured JSON logging

### Frontend (Client)
- **Framework**: Next.js 14+ (App Router)
- **Language**: TypeScript 5+
- **Styling**: Tailwind CSS + CSS Modules
- **API Client**: Fetch API with TypeScript
- **State Management**: React Hooks + Context API
- **Testing**: Jest + React Testing Library

### Shopify Integration
- **Development Store**: Free Shopify development store
- **Theme**: Custom Liquid templates with app blocks
- **API**: Shopify Admin REST API

### DevOps
- **Containerization**: Docker + Docker Compose
- **Version Control**: Git/GitHub
- **Deployment**: Replit / Railway / Heroku compatible

## 📦 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- Shopify Partner Account (free)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd shopify-pricing-engine
```

2. **Start with Docker Compose** (Recommended)
```bash
docker-compose up --build
```

3. **Or run services individually**

**Backend:**
```bash
cd server
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd client
npm install
npm run dev
```

### Access Points
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **API ReDoc**: http://localhost:8000/redoc

## 📖 Documentation

Comprehensive documentation is available in the `docs/` folder:

- [Architecture Overview](./docs/ARCHITECTURE.md)
- [API Documentation](./docs/API_DOCUMENTATION.md)
- [Setup Guide](./docs/SETUP_GUIDE.md)
- [Shopify Integration Guide](./docs/SHOPIFY_INTEGRATION.md)
- [Deployment Guide](./docs/DEPLOYMENT.md)
- [Development Guide](./docs/DEVELOPMENT.md)

## 🧪 Testing

**Backend Tests:**
```bash
cd server
pytest
pytest --cov=app tests/
```

**Frontend Tests:**
```bash
cd client
npm test
npm run test:coverage
```

## 🔧 Configuration

### Environment Variables

**Server (.env):**
```env
ENVIRONMENT=development
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost:3000,https://*.myshopify.com
SHOPIFY_API_KEY=your_api_key_here
SHOPIFY_API_SECRET=your_api_secret_here
```

**Client (.env.local):**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_SHOPIFY_DOMAIN=your-store.myshopify.com
```

## 🎯 Demo ZIP Codes

The following test ZIP codes return different prices:

| ZIP Code | Price   | Location      |
|----------|---------|---------------|
| 75028    | $1,499  | Flower Mound, TX |
| 10001    | $1,699  | New York, NY  |
| 90210    | $1,799  | Beverly Hills, CA |

## 🛣️ Roadmap

- [x] Phase 1: Project Architecture & Folder Structure
- [ ] Phase 2: Backend API Development
- [ ] Phase 3: Frontend Development
- [ ] Phase 4: Shopify Integration
- [ ] Phase 5: Testing & Quality Assurance
- [ ] Phase 6: Deployment & Documentation

## 🤝 Contributing

This is an assignment project. For production use, please follow standard contribution guidelines.

## 📄 License

MIT License - See LICENSE file for details

## 👤 Author

Created as part of AI Solutions Engineer / AI Automation Developer application.

**Time Investment**: Phase 1 - 45 minutes

---

**Note**: This project demonstrates production-grade architecture, clean code principles, and scalable design patterns suitable for enterprise applications.
