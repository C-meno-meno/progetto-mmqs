FROM node:20-alpine

WORKDIR /app

# Il container gira con l'utente non privilegiato "node" (già presente nell'immagine):
# /app gli appartiene, così può creare node_modules e la cartella .expo.
RUN chown node:node /app
USER node

COPY package*.json ./
# --no-save: package-lock.json è copiato come root e non va riscritto durante l'installazione.
RUN npm install --no-save --legacy-peer-deps

COPY . .

EXPOSE 8081 19000 19001

ENV EXPO_NO_DOTENV=1

CMD ["npx", "expo", "start", "--lan", "--no-dev", "--minify"]
