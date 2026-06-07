# Encontrar estações

## O FAB central de pesquisa

Cada separador na barra de navegação inferior envolve um grande **FAB de pesquisa** no centro. É o único ponto de toque para encontrar estações em toda a aplicação:

- **De qualquer separador** → abre o ramo Pesquisa.
- **Na vista de resultados de pesquisa ou Mapa** → abre a folha de **Critérios** (tipo de combustível, raio, origem, modo rota).
- **Dentro da folha de Critérios** → um segundo toque **executa** a pesquisa.

O botão é sensível ao contexto: o ícone e a sugestão mudam para corresponderem ao que ele vai fazer e, em modo rota, fica esbatido até introduzires um destino. Os antigos botões inline "Pesquisar perto" e "Pesquisar ao longo da rota" desapareceram — o FAB faz tudo.

## Modos de pesquisa

Na folha de critérios escolhes como a aplicação procura estações:

### Perto (GPS)
Usa a tua localização atual. Escolhe:
- **Tipo de combustível** — Diesel, E5, E10, Super 98, LPG, CNG ou carregamento EV (a lista adapta-se ao teu país)
- **Raio** — 1 a 50 km
- **Ordenação** — por preço (predefinição) ou por distância

A lista de resultados mostra a marca, morada, estado de abertura, frescura ("há 2 min") e o preço.

### Por código postal
Escreve um código postal correspondente ao formato do teu país ativo (5 dígitos DE, 5 dígitos FR, 4 dígitos AT, etc.). Útil para verificar preços antes de uma viagem.

### Por cidade
Escreve o nome de uma cidade. A aplicação usa o OpenStreetMap Nominatim para geocodificar. Os resultados ficam em cache por 24 horas.

### Ao longo de uma rota
Muda a origem para **Rota** e introduz um destino — vê [Planeamento de rota](User-pt-Route-Planning) para o fluxo completo, incluindo o modo "Melhores paragens".

## Filtros

Dentro da folha de critérios, toca na linha de filtros para refinar:

- **Aberto agora** — exclui estações fechadas
- **Comodidades** — lavagem de carros, loja, casas de banho, ar, lavagem de jato (quando reportado pela fonte de dados)
- **Métodos de pagamento aceites** — Apple Pay, Google Pay, contactless, apps de marca, etc.
- **Estações ignoradas** — estações previamente ocultadas mantêm-se ocultas em todas as pesquisas

## Radar de estações

O **Radar de estações** é uma varredura ao vivo, com um só toque, centrada na tua posição GPS atual. Difere de uma pesquisa normal por atualizar ativamente a tua localização e consultar um amplo corredor de 60 km de estações próximas, juntando depois uma procura direta no raio para que o resultado inclua sempre tudo o que uma pesquisa normal encontraria.

![Radar de estações — a pílula Iniciar radar de estações na vista dividida de resultados e mapa](screenshots/radar-start.png)

**Como usar:**

1. Faz uma pesquisa normal Perto para obteres uma primeira lista de resultados.
2. Surge uma **pílula flutuante Iniciar radar de estações** no canto inferior direito dos resultados.
3. Toca nela — a aplicação atualiza o teu GPS, obtém e guarda em cache as localizações das estações e muda a lista para o modo *resultado do Radar de estações*.
4. Os resultados ficam ordenados por distância, com os preços do teu tipo de combustível preferido.
5. Toca em **Parar radar** (a mesma pílula, agora com um ícone de paragem) para o fechares e voltares à lista normal.

O radar mantém o tráfego de rede baixo: as *localizações* das estações são estáveis (os postos não se movem), por isso ficam em cache até uma hora e são reutilizadas entre toques. Apenas o *preço* de uma estação de que te estás a aproximar é obtido no momento.

![Radar de estações a funcionar — pins de preço ao vivo no mapa com código de cores (de barato a caro), resultados ordenados por distância com uma barra de proximidade, e a pílula Parar radar](screenshots/radar-active.png)

**Durante a gravação de um trajeto**, o radar corre continuamente e fixa um cartão **Estação mais próxima** no topo do ecrã de gravação. Mostra:
- Nome da estação e preço do teu combustível preferido
- Distância, com uma barra de proximidade que enche até 100 % à medida que chegas à estação
- Desliza para a esquerda/direita para percorrer a lista ordenada de candidatos

Quando conduzes dentro do raio de aproximação configurado, o cartão fixa-se nessa estação e a sobreposição PiP muda para uma grande exibição de preço.

## Indicador de frescura

Cada resultado mostra quando o preço foi atualizado pela última vez. Cores:

- **Verde** — menos de 5 minutos
- **Amarelo** — 5–30 minutos
- **Laranja** — até algumas horas (offline ou cache antiga)
- **Contorno vermelho** — claramente desatualizado, mais de um dia

Se vires dados desatualizados, toca no botão de atualizar no topo. A aplicação volta a tentar a API em direto.

## Vista de mapa

Muda para o separador **Mapa**. Cada estação na vista é um pin:

- **Cor** reflete o preço relativamente ao intervalo na vista (verde = barato, vermelho = caro)
- **Marcadores de cluster** aparecem quando dás zoom para fora; toca para aproximar
- **Toca num pin** para veres um cartão informativo compacto com o preço e um botão de ação

Mantém premido o mapa para colocar um marcador personalizado e pesquisar a partir desse ponto.

O mapa usa o OpenStreetMap — gratuito, sem dependência da Google, totalmente respeitador da privacidade.

## Ações por deslize nos cartões de resultado

Em qualquer cartão de estação na lista:

- **Deslizar para a direita** — abre na tua aplicação de navegação predefinida (Google Maps, Waze, OsmAnd, Organic Maps)
- **Deslizar para a esquerda** — oculta a estação dos resultados (podes voltar a mostrar em **Definições → Estações ignoradas**)

## Detalhe da estação

Toca numa estação para ver:

- Um **cabeçalho de marca** proeminente no topo — recorre a marca → nome → rua, por isso um Intermarché com campo de marca vazio ainda aparece "Intermarché" em grande em vez do nome da rua.
- Morada completa + horários
- Todos os tipos de combustível + preços (se reportados) numa secção dedicada
- Métodos de pagamento aceites (e um atalho para abrir a aplicação de pagamento)
- Programas de fidelização de marca aceites
- Histórico de preços (últimos 30 dias, se o teu telemóvel registou algum)
- Recomendação "Melhor hora para abastecer" (após a fase de aprendizagem — vê [Histórico de preços](User-pt-Price-History-And-Predictions))
- Avaliar a estação (★ 1–5) — privado, privado-com-sincronização ou partilhado
- Adicionar a favoritos
- Definir um alerta de preço

A AppBar no topo é intencionalmente minimalista — seta de voltar + ações. O nome da estação e o chip do preço mais barato costumavam estar lá mas duplicavam o cabeçalho de marca no corpo, por isso foram retirados. Também já não há animação de entrada; a página aparece limpa.

## Widget de ecrã principal

Adiciona o widget Tankstellen ao teu ecrã principal Android para teres preços de relance sem abrir a aplicação.

- O widget mostra o teu favorito mais barato (ou a estação mais próxima) e o preço atual.
- Toca no widget — abre diretamente o detalhe da estação. A rota está correta quer a aplicação tenha sido morta a frio quer já esteja quente na memória.
- Toca no **ícone de atualizar** — puxa os preços em direto em segundo plano sem sequer abrir a aplicação.
- Os preços em segundo plano são atualizados automaticamente a cada 30 min (a carregar) ou 1 h (caso contrário), respeitando o Doze.

Se o widget mostrar dados desatualizados e o ícone de atualizar não ajudar, vê [Resolução de problemas](User-pt-Troubleshooting-FAQ#o-widget-de-ecra-principal-nao-atualiza).

---

**Ver também:** [Favoritos e alertas](User-pt-Favorites-And-Alerts) · [Planeamento de rota](User-pt-Route-Planning)
**Seguinte:** [Favoritos e alertas →](User-pt-Favorites-And-Alerts)
