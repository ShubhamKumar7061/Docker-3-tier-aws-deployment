FROM nginx:alpine

# Remove default Nginx static files
RUN rm -rf /usr/share/nginx/html/*

# Copy your built frontend assets
COPY . /usr/share/nginx/html

# Copy custom Nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy environment script
COPY env.sh /env.sh
RUN chmod +x /env.sh

# Expose port 80
EXPOSE 80

# Run script then Nginx
ENTRYPOINT ["/env.sh"]
CMD ["nginx", "-g", "daemon off;"]
