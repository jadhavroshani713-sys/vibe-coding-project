# Stage 1: Build the React application
FROM node:18-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Stage 2: Serve the application using Nginx
FROM nginx:alpine
# Copy the custom build to nginx's serve path
COPY --from=build /app/dist /usr/share/nginx/html
# Clean up default nginx files
RUN rm /etc/nginx/conf.d/default.conf
# Copy custom nginx config to handle React Router if needed
COPY nginx.conf /etc/nginx/conf.d/

# Expose port 8080 for Cloud Run
EXPOSE 8080
# Update nginx to listen on 8080 since Cloud Run expects that
RUN sed -i 's/listen\(.*\)80;/listen 8080;/' /etc/nginx/conf.d/nginx.conf

CMD ["nginx", "-g", "daemon off;"]
