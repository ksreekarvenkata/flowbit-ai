# Dockerfile for Next.js frontend
FROM node:18-alpine

WORKDIR /usr/src/app

# Copy package files and install dependencies
COPY package.json package-lock.json* ./
RUN npm install --legacy-peer-deps

# Copy the entire app
COPY . .

# Build the Next.js app
RUN npm run build

EXPOSE 3000

# Start the app
CMD ["npm", "run", "start"]

