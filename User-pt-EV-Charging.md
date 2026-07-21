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

## OpenChargeMap

Todos os dados de carregamento EV da app vêm do [OpenChargeMap](https://openchargemap.org) (OCM) — o maior registo aberto de estações de carregamento do mundo, mantido pela sua comunidade.

### Como a app o utiliza

A app consulta a API POI do OCM em direto para a área que estás a ver:

- **Sobreposição do mapa** — com **Mostrar EV no mapa** ativo, os carregadores à volta do centro do mapa são obtidos e desenhados como pinos azuis.
- **Pesquisa EV** — escolher o tipo **EV** na folha de critérios lança uma pesquisa por raio no OpenChargeMap.

As estações obtidas ficam em cache no dispositivo, por isso os últimos resultados continuam visíveis offline. Se o OpenChargeMap não responder, a app recorre a um pequeno **conjunto de dados de demonstração** integrado em vez de um mapa vazio — se vires a mesma mão-cheia de estações genéricas por todo o lado, é esse recurso a avisar-te de que a obtenção em direto falhou (verifica a ligação ou a chave API).

### Pedir a tua própria chave API gratuita

A app inclui uma chave OpenChargeMap partilhada integrada, por isso **os dados EV funcionam logo à partida, sem configuração**. Ainda assim podes usar uma chave pessoal: ganhas o teu próprio limite de pedidos (a chave partilhada é limitada entre todos os utilizadores) e o OpenChargeMap vê o uso real dos seus dados. A chave é gratuita:

1. Cria uma conta em [openchargemap.org](https://openchargemap.org) — **Sign In → Register**.
2. Com sessão iniciada, abre **My Profile → My Apps** ([map.openchargemap.io/#/profile/applications](https://map.openchargemap.io/#/profile/applications)).
3. Escolhe **Register an Application**, escreve uma breve descrição (p. ex. «uso pessoal») e submete. A tua **chave API** (um UUID como `123e4567-…`) é gerada de imediato.

### Configurar a chave na app

Copia a chave e cola-a em **Definições → Chaves API → OpenChargeMap**. Fica guardada no armazenamento seguro do dispositivo (o mesmo cofre que a chave da Alemanha), nunca sai do teu dispositivo e só é enviada ao próprio OpenChargeMap. Limpa o campo para voltares à chave partilhada integrada.

### Contribuir

O OpenChargeMap são dados abertos mantidos pela comunidade. Se faltar um carregador ou algo estiver errado, inicia sessão em [openchargemap.org](https://openchargemap.org) e adiciona-o ou corrige-o lá — a app recolhe a correção na próxima obtenção, tal como qualquer outra app baseada em OCM.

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
