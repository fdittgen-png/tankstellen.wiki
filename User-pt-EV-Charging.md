# Carregamento EV

A Tankstellen não é só para combustível — integra dados de estações de carregamento EV em todo o mundo via [OpenChargeMap](https://openchargemap.org).

## Ativar EV

Abre **Definições → Veículos** e cria um perfil de veículo EV, ou alterna o interruptor **Mostrar EV no mapa** na sobreposição do mapa.

Um perfil de veículo EV tem:

- **Capacidade da bateria** (kWh)
- **Potência máxima de carregamento AC** (kW)
- **Potência máxima de carregamento DC** (kW)
- **Conectores suportados** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3-pin

Quando pesquisas, a aplicação filtra as estações para as que são compatíveis com os conectores do teu veículo.

## Chave API do OpenChargeMap *(opcional)*

O OpenChargeMap funciona sem chave a um limite de taxa lento. Para resultados mais rápidos obtém uma chave gratuita:

- Cria uma conta em [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Cola em **Definições → Chaves API → OpenChargeMap**.

A chave é guardada de forma segura no dispositivo (mesmo cofre que a chave da Alemanha).

## Pesquisar

Toca no **FAB central de pesquisa**, escolhe o tipo de combustível **EV** na folha de critérios e executa a pesquisa. Também podes usar:

- **Pesquisa por raio** — igual ao combustível, mas devolve estações de carregamento
- **Filtros**: tipos de conector, kW mínimo, apenas estações atualmente disponíveis (estado em tempo real quando reportado)

As estações EV aparecem como pins azuis no mapa. A intensidade da cor reflete a potência de carregamento (azul claro = AC lento, azul escuro = DC rápido).

## Detalhe da estação (EV)

Uma página de detalhe de estação EV mostra:

- **Conectores** — tipo, quantidade, potência máxima por conector
- **Tarifa** — preço por kWh quando conhecido (nem todos os operadores publicam)
- **Rede** — por exemplo Ionity, Fastned, Tesla
- **Estado de disponibilidade** — em tempo real quando reportado
- **Comodidades** — comida, casas de banho, lojas
- **Horários** — 24/7 ou especificado pelo operador
- **Avaliações** — de utilizadores do OpenChargeMap

## Favoritos e alertas

Estações EV podem ser favoritadas tal como as estações de combustível. Em telemóveis em paisagem e tablets a lista de favoritos e o painel de alertas aparecem **lado a lado** (vê [Favoritos e alertas](User-pt-Favorites-And-Alerts)). Os alertas de preço são menos úteis para carregamento porque a maioria dos operadores usa tarifas planas por kWh — mas os alertas de disponibilidade de conector estão no roadmap.

## Transfronteiriço

Versões anteriores filtravam silenciosamente estações fora do teu "país ativo". Isto foi intencionalmente removido — se conduzes da Alemanha para França vês a infraestrutura de carregamento de ambos os países no mesmo mapa. Com 17 países suportados e a cobertura mundial do OpenChargeMap, viagens transfronteiriças funcionam logo de início.

---

**Ver também:** [Encontrar estações](User-pt-Finding-Stations) · [Planeamento de rota](User-pt-Route-Planning)
**Seguinte:** [Consumo e OBD2 →](User-pt-Consumption-And-OBD2)
