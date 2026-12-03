FROM node:20-alpine

WORKDIR /app

COPY package*.json ./

# Il container gira con l'utente non privilegiato "node" (già presente nell'immagine):
# /app e i file package*.json gli appartengono, così può installare le dipendenze
# e creare node_modules e la cartella .expo.
RUN chown -R node:node /app
USER node

# npm ci usa le versioni bloccate in package-lock.json; --ignore-scripts non esegue
# gli script dei pacchetti (l'unico che ne ha uno, fsevents, serve solo su macOS).
RUN npm ci --ignore-scripts --legacy-peer-deps

COPY . .

EXPOSE 8081 19000 19001

ENV EXPO_NO_DOTENV=1

CMD ["npx", "expo", "start", "--lan", "--no-dev", "--minify"]
