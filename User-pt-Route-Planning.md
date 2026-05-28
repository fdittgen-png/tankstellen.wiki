# Planeamento de rota

Encontra a paragem certa para abastecer numa viagem planeada — não apenas "mais barato perto de mim", mas "mais barato no caminho".

## Iniciar uma pesquisa de rota

Toca no **FAB central de pesquisa** e muda a origem para **Rota** na folha de critérios. Introduz:

- **Origem** — a tua localização GPS atual ou escreve uma cidade/código postal de origem
- **Destino** — cidade, código postal ou coordenadas
- **Tipo de combustível** — o combustível que procuras
- **Comprimento do segmento** — quão afastadas devem estar as estações candidatas (50 a 1000 km)
- **Estratégia de pesquisa** — vê abaixo

O FAB fica esbatido até o destino e o tipo de combustível estarem preenchidos; um segundo toque executa então a pesquisa. A aplicação consulta o serviço de roteamento de dados abertos (OSRM) para calcular uma polilinha, depois recolhe amostras de estações candidatas perto da polilinha e obtém os preços delas.

## Resultados parciais em streaming

Uma rota pode atravessar vários países e uma API de país lenta não deve fazer-te esperar pelas restantes. A pesquisa de rota faz agora streaming de **resultados parciais** — à medida que cada país responde, as suas estações aparecem na lista e um pequeno banner mostra que fontes ainda estão pendentes. Podes tocar num resultado barato assim que chega sem esperar que o país mais lento termine.

## As estratégias

### 🏆 Melhores paragens *(predefinição)*

Apresenta as **3–5 estações mais baratas ao longo da rota** como chips classificados no topo da lista de resultados. Os desvios são mantidos curtos para que os chips sejam realisticamente alcançáveis. É o que a maioria dos condutores quer: uma shortlist curta, ordenada por preço, pronta a tocar.

### 🎯 Mais barato

Escolhe a única estação de preço mais baixo em toda a rota.

Melhor para: viagens longas em que só abasteces uma vez e queres a poupança máxima.

### ⚖️ Equilibrado

Pontua cada candidato por uma mistura de preço e proximidade à polilinha. Uma estação a 5 km da rota mas 10 c/L mais barata pode ganhar; uma estação a 50 km da rota tem de ser muito mais barata para ganhar.

Melhor para: viagens do dia a dia em que um pequeno desvio é aceitável.

### 📏 Uniforme

Divide a rota em segmentos iguais e sugere uma paragem por segmento.

Melhor para: viagens transfronteiriças de longa distância em que sabes que vais abastecer várias vezes.

## Resultados

A lista de resultados mostra:

- **Distância desde a origem** — quão longe ao longo da rota está cada estação
- **Desvio** — quantos km extra adicionas em comparação com a rota direta
- **Preço**
- **Poupança vs. média** — comparada com a média na rota
- **Deslizar para a direita** — abrir a estação na tua aplicação de navegação

Muda para **Todas as estações** se quiseres ver todas as estações ao longo da rota, não apenas as melhores paragens. O mapa mostra a polilinha e todos os pins.

## Dicas

- Define **Evitar autoestradas** no teu perfil se quiseres que o router prefira estradas secundárias.
- Para rotas muito longas (>500 km), dá à pesquisa alguns segundos extra — recolhe amostras de muitas estações por país.
- Se a origem é "GPS automático" e ficas offline, a pesquisa de rota recorre às últimas coordenadas fixadas.
- Uma rota que atravesse 3+ países vai-se preenchendo progressivamente — o banner de resultados parciais indica que APIs ainda estão a responder.

## Itinerários guardados

Toca em **Guardar rota** no ecrã de resultados para guardar a rota para mais tarde. Os itinerários guardados aparecem no topo do formulário de pesquisa de rota; toca para voltar a executar a pesquisa com preços frescos.

---

**Ver também:** [Encontrar estações](User-pt-Finding-Stations) · [Favoritos e alertas](User-pt-Favorites-And-Alerts)
**Seguinte:** [Carregamento EV →](User-pt-EV-Charging)
