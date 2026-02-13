FROM node:22-alpine

WORKDIR /app

COPY package*.json nest-cli.json tsconfig*.json ./
COPY src ./src

RUN npm ci
RUN npm run build

EXPOSE 3000
CMD ["node", "dist/main.js"]
