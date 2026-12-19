# ============================================
# Dockerfile for Contact Book App
# ============================================
# Step 1: Use Node.js Alpine (small & fast)
FROM node:18-alpine

# Step 2: Set working directory inside container
WORKDIR /app

# Step 3: Copy package files first (for layer caching)
COPY package*.json ./

# Step 4: Install dependencies
RUN npm install --production

# Step 5: Copy all source code
COPY . .

# Step 6: Expose the port the app runs on
EXPOSE 3000

# Step 7: Health check (Kubernetes will use this)
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/api/contacts || exit 1

# Step 8: Start the application
CMD ["node", "app.js"]
