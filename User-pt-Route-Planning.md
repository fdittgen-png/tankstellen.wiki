# Planeamento de Rota

Encontra a paragem certa para abastecer numa viagem planeada — não apenas "mais barato perto de mim", mas "mais barato no caminho".

## Iniciar uma pesquisa de rota

No separador **Pesquisa**, escolhe **Rota**. Introduz:

- **Partida** — a tua localização GPS atual, ou introduz cidade/código postal de partida
- **Destino** — cidade, código postal ou coordenadas
- **Tipo de combustível** — o combustível que procuras
- **Comprimento do segmento** — a que distância devem estar as estações candidatas (50 a 1000 km)
- **Estratégia de pesquisa** — ver abaixo

A aplicação consulta o serviço de rotas de dados abertos (OSRM) para calcular uma polilinha, depois amostra estações candidatas perto da polilinha e obtém os preços.

## As três estratégias

### 🎯 Mais barato

Escolhe a estação com o preço mais baixo em toda a rota.

Melhor para: viagens longas onde só abasteces uma vez e queres a poupança máxima.

### ⚖️ Equilibrado *(predefinição)*

Pontua cada candidato por uma mistura de preço e proximidade à polilinha. Uma estação 5 km fora da rota mas 10 c/L mais barata pode ganhar; uma estação 50 km fora da rota tem de ser muito mais barata para ganhar.

Melhor para: a maioria das viagens do dia a dia onde um pequeno desvio é aceitável.

### 📏 Uniforme

Divide a rota em segmentos iguais e sugere uma paragem por segmento.

Melhor para: viagens transfronteiriças de longa distância onde sabes que vais abastecer várias vezes.

## Resultados

A lista de resultados mostra:

- **Distância desde a partida** — quão longe ao longo da rota está cada estação
- **Desvio** — quantos km extra adicionas vs. a rota direta
- **Preço**
- **Poupança vs. média** — comparada com a média na rota
- **Deslizar para a direita** — abre a estação na tua aplicação de navegação

Muda para **Todas as estações** se quiseres ver cada estação ao longo da rota, não apenas as melhores paragens. O mapa mostra a polilinha e todos os marcadores.

## Dicas

- Define **Evitar autoestradas** no teu perfil se quiseres que o roteador prefira estradas secundárias.
- Para rotas muito longas (>500 km), dá alguns segundos extra à pesquisa — amostra muitas estações.
- Se a partida for "GPS automático" e ficares offline, a pesquisa de rota recorre às últimas coordenadas fixadas.

## Itinerários guardados

Toca em **Guardar rota** no ecrã de resultados para manter a rota para mais tarde. Os itinerários guardados aparecem no topo do formulário de pesquisa de rota; toca para repetir a pesquisa com preços atualizados.

---

**Seguinte:** [Carregamento EV →](User-pt-EV-Charging)
