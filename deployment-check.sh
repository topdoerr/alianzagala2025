#!/bin/bash
echo "🔍 Deployment Diagnostics"
echo "Node version: $(node --version)"
echo "NPM version: $(npm --version)" 
echo "Environment: $NODE_ENV"
echo "Port: $PORT"
echo "Static files check:"
ls -la server/public/ 2>/dev/null || echo "No static files found"
echo "Built server check:"
ls -la dist/index.js 2>/dev/null || echo "No built server found"
echo "Database connectivity:"
echo "DATABASE_URL set: $([ -n \"$DATABASE_URL\" ] && echo \"Yes\" || echo \"No\")"
echo "STRIPE_SECRET_KEY set: $([ -n \"$STRIPE_SECRET_KEY\" ] && echo \"Yes\" || echo \"No\")"

