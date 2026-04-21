# Carregamento EV

O Tankstellen não é só para combustível — integra dados de estações de carregamento EV em todo o mundo via [OpenChargeMap](https://openchargemap.org).

## Ativar EV

Abre **Definições → Veículos** e cria um perfil de veículo EV, ou liga a alternância **Mostrar EV no mapa** na sobreposição do mapa.

Um perfil de veículo EV tem:

- **Capacidade da bateria** (kWh)
- **Potência máxima de carregamento AC** (kW)
- **Potência máxima de carregamento DC** (kW)
- **Conectores suportados** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3 pinos

Ao pesquisar, a aplicação filtra as estações para aquelas compatíveis com os conectores do teu veículo.

## Chave de API do OpenChargeMap *(opcional)*

O OpenChargeMap funciona sem chave com um limite de pedidos mais lento. Para resultados mais rápidos obtém uma chave gratuita:

- Cria uma conta em [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Cola em **Definições → Chaves de API → OpenChargeMap**.

A chave é armazenada em segurança no dispositivo (mesmo cofre da chave da Alemanha).

## Pesquisa

No separador principal **Pesquisa**, escolhe o tipo de combustível **EV**. Também podes usar:

- **Pesquisa por raio** — igual ao combustível, mas devolve estações de carregamento
- **Filtros**: tipos de conectores, kW mínimos, apenas estações atualmente disponíveis (estado em tempo real quando reportado)

As estações EV aparecem como marcadores azuis no mapa. A intensidade da cor reflete a potência de carregamento (azul claro = AC lento, azul escuro = DC rápido).

## Detalhe da estação (EV)

Uma página de detalhe de estação EV mostra:

- **Conectores** — tipo, quantidade, potência máxima por conector
- **Tarifa** — preço por kWh quando conhecido (nem todos os operadores publicam)
- **Rede** — por exemplo Ionity, Fastned, Tesla
- **Estado de disponibilidade** — em tempo real quando reportado
- **Comodidades** — comida, casas de banho, compras
- **Horários** — 24/7 ou especificados pelo operador
- **Avaliações** — de utilizadores do OpenChargeMap

## Favoritos e alertas

As estações EV podem ser adicionadas aos favoritos, tal como as estações de combustível. Os alertas de preço são menos úteis para carregamento porque a maioria dos operadores usa tarifas fixas por kWh — mas alertas de disponibilidade de conector estão no roadmap.

## Transfronteiriço

Versões anteriores filtravam silenciosamente estações fora do teu "país ativo". Isto foi removido intencionalmente — se conduzires da Alemanha para França, vês a infraestrutura de carregamento de ambos os países no mesmo mapa.

---

**Seguinte:** [Consumo e OBD2 →](User-pt-Consumption-And-OBD2)
