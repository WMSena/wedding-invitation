FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN if [ -f package.json ]; then npm install --production; fi
COPY . .
EXPOSE 30011
ENV PORT=30011
CMD ["node", "server.js"]