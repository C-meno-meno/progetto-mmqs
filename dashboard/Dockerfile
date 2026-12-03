# Dev server Vite per la web dashboard (VIEW). Build di produzione (nginx) rimandata.
FROM node:20-alpine

WORKDIR /app

# Il container gira con l'utente non privilegiato "node" (già presente nell'immagine):
# /app gli appartiene, così può creare node_modules e la cache di Vite (node_modules/.vite).
RUN chown node:node /app
USER node

# Installa le dipendenze sfruttando la cache dei layer.
COPY package.json ./
RUN npm install

COPY . .

EXPOSE 5173
CMD ["npm", "run", "dev"]
