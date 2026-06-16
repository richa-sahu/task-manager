FROM nginx:alpine
COPY app/index.html /usr/share/nginx/html/index.html
COPY app/login.html /usr/share/nginx/html/login.html
COPY app/tasks.html /usr/share/nginx/html/tasks.html
EXPOSE 80
