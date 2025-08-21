# Hispanic Heritage Gala Event Management System

## Overview

This is a full-stack event management application for the Hispanic Heritage Gala 2025. The system handles ticket sales, seat selection, donations, event administration, and auction management. Built with a modern React frontend and Express backend, it provides a complete production-ready solution for managing cultural events with features like interactive seat selection, secure checkout, live/silent auctions, and comprehensive admin dashboard.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript and Vite for fast development
- **UI Components**: Shadcn/ui component library with Radix UI primitives for accessibility
- **Styling**: Tailwind CSS with custom pink theme colors for brand consistency
- **Routing**: Wouter for lightweight client-side routing
- **State Management**: TanStack Query for server state management and caching
- **Form Handling**: React Hook Form with Zod validation for type-safe forms

### Backend Architecture
- **Runtime**: Node.js with Express.js framework
- **Language**: TypeScript with ES modules
- **API Design**: RESTful API with consistent error handling middleware
- **Data Storage**: In-memory storage with interface for future database integration
- **Development**: Vite integration for hot reload in development mode

### Data Storage Solutions
- **Current**: PostgreSQL database with Drizzle ORM for production-ready data persistence
- **Implementation**: Full database integration replacing in-memory storage
- **Schema**: Complete schema with Users, Tickets, Donations, Event Settings, Auctions, and Authentication
- **Security**: Protected routes with database-backed user verification and team authentication

### Authentication and Authorization
- **Implementation**: Replit Auth with OpenID Connect integration for team member authentication
- **Database**: PostgreSQL session storage with user management and team verification
- **Access Control**: Protected admin routes requiring Alianza team member verification
- **Features**: Secure login/logout, session management, and role-based dashboard access

### External Dependencies
- **Database**: PostgreSQL database with Drizzle ORM for production-ready data persistence
- **Payment Processing**: Stripe integration for secure payments across all transaction types (tickets, donations, auctions)
- **Development Tools**: Replit-specific plugins for cloud development environment
- **UI Framework**: Comprehensive Radix UI component set for accessible interfaces
- **Charts**: Recharts for data visualization in admin dashboard
- **Styling**: PostCSS with Tailwind for optimized CSS processing
- **Voice AI**: ElevenLabs integration with Oscar Moises voice (fD5idnI5WFkZhAGLxAte) and trained agent responses

### Key Features
- **Seat Selection**: Interactive ballroom table layout matching Winter Park Events Center Grand Ballroom with round table seating - all tables have 9 seats each across VIP, Premium, and General categories
- **Checkout System**: Multi-step purchase flow with customer information collection
- **Donation System**: Real-time donation tracking with progress visualization and form handling
- **Live Auction**: Real-time bidding system with automatic updates and bid tracking
- **Silent Auction**: Self-service bidding platform for silent auction items using real database integration
- **Navigation Structure**: Updated menu with About Us, Past Galas, Summer Programs, Silent Auction, and Become a Sponsor
- **Admin Dashboard**: Analytics, ticket management, donation tracking, auction management, and event settings
- **Team Portal**: Professional team member landing page at `/team` with authentication and dashboard access
- **Separate Admin Access**: Dedicated /admin page for team authentication and dashboard access, keeping public interface clean
- **YouTube Video Integration**: Hero section with embedded YouTube video background
- **Official Gala Content**: Integrated official sponsorship tiers, pricing, and contact information
- **Production Ready**: All sample data removed, clean auction management system ready for team content upload
- **Responsive Design**: Mobile-first approach with Tailwind breakpoints
- **Real-time Updates**: TanStack Query for automatic data synchronization
- **Form Validation**: Comprehensive validation for checkout, donation, and admin forms
- **Voice AI Assistant**: ElevenLabs-powered conversational AI with Oscar Moises voice trained on comprehensive gala knowledge including event details, pricing, sponsorship, auction items, venue information, and organizational mission
- **Payment Integration**: Comprehensive Stripe payment processing for all transaction types including tickets, donations, auction bids, and sponsorship purchases with secure checkout flows, payment verification, and confirmation pages

### API Structure
- **Tickets**: CRUD operations with seat management and order tracking
- **Donations**: Creation and retrieval with donor information
- **Analytics**: Revenue tracking, ticket sales by type, and donation summaries
- **Event Settings**: Configuration management for event details and pricing

The application is designed for scalability with clear separation of concerns, type safety throughout the stack, and a foundation ready for production deployment with database integration.

## Deployment Configuration

### Production Deployment Ready
- **Configuration**: Complete deployment setup with replit.toml and production scripts
- **Build Process**: Automated build pipeline with proper static file placement
- **Environment**: Production-ready configuration with NODE_ENV=production
- **Scripts**: Custom deployment script (deploy.sh) for streamlined production builds
- **Static Files**: Proper build output routing from dist/public to server/public for production serving

### Deployment Commands
- **Development**: `npm run dev` (NODE_ENV=development)
- **Production Build**: `npm run build` (builds both frontend and backend)
- **Production Start**: `npm run start` (NODE_ENV=production node dist/index.js)
- **Deployment Helper**: `./deploy.sh` (complete build and file preparation)

### Production Configuration Files
- **replit.toml**: Deployment configuration with production commands and environment
- **deploy.sh**: Build script ensuring proper static file placement for production
- **Built Assets**: Frontend builds to dist/public, copied to server/public for serving

The deployment is configured to resolve the security blocking issues by using production commands (npm run start) instead of development commands (npm run dev) and properly setting NODE_ENV=production for deployment.