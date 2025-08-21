#!/bin/bash

echo "🏗️  Building application for production deployment..."

# Build the application
npm run build

echo "📁 Copying static files to server directory..."

# Ensure the server/public directory exists and copy built files
rm -rf server/public
cp -r dist/public server/

echo "✅ Production build completed!"
echo "🚀 Ready for deployment with 'npm run start'"
echo ""
echo "Files ready:"
echo "  - Built server: dist/index.js"  
echo "  - Static files: server/public/"
echo ""
echo "The deployment will run:"
echo "  NODE_ENV=production node dist/index.js"