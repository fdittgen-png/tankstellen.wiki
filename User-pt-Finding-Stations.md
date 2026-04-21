# Encontrar Estações de Serviço

Três formas de pesquisar, mais a vista de mapa.

## Modos de pesquisa

### Nas proximidades (GPS)
Usa a tua localização atual. Escolhe:
- **Tipo de combustível** — Diesel, E5, E10, E98, GPL, GNC ou carregamento EV
- **Raio** — 1 a 50 km
- **Ordenação** — por preço (predefinição) ou por distância

A lista de resultados mostra a marca, morada, estado de abertura, atualização ("há 2 min") e preço.

### Por código postal
Introduz um código postal no formato do país ativo (5 dígitos DE, 5 dígitos FR, etc.). Útil para verificar preços antes de uma viagem.

### Por cidade
Introduz o nome de uma cidade. A aplicação usa o OpenStreetMap Nominatim para geocodificar. Os resultados ficam em cache durante 24 horas.

## Filtros

Toca no ícone de filtro para afinar os resultados:

- **Aberto agora** — exclui estações fechadas
- **Comodidades** — lavagem automóvel, loja, casas de banho, ar, lavagem a jato (quando reportado pela fonte de dados)
- **Métodos de pagamento aceites** — Apple Pay, Google Pay, sem contacto, aplicações de marca, etc.
- **Estações ignoradas** — estações previamente ocultadas permanecem ocultas em todas as pesquisas

## Indicador de atualização

Cada resultado mostra quando o preço foi atualizado pela última vez. Cores:

- **Verde** — menos de 5 minutos
- **Amarelo** — entre 5 e 30 minutos
- **Laranja** — até algumas horas (offline ou cache antiga)
- **Contorno vermelho** — claramente desatualizado, há mais de um dia

Se vires dados desatualizados, toca no botão de atualização no topo. A aplicação volta a tentar a API em tempo real.

## Vista de mapa

Muda para o separador **Mapa**. Cada estação à vista é um marcador:

- A **cor** reflete o preço relativo à gama visível (verde = barato, vermelho = caro)
- **Marcadores agrupados** aparecem quando afastas a vista; toca para aproximar
- **Toca num marcador** para ver um cartão compacto com o preço e um botão de ação

Mantém premido o mapa para largar um marcador personalizado e pesquisar a partir desse ponto.

O mapa usa o OpenStreetMap — gratuito, sem dependência da Google, totalmente respeitador da privacidade.

## Ações de deslizar nos cartões de resultado

Em qualquer cartão de estação na lista:

- **Deslizar para a direita** — abre na tua aplicação de navegação predefinida (Google Maps, Waze, OsmAnd, Organic Maps)
- **Deslizar para a esquerda** — oculta a estação dos resultados (podes reverter em **Definições → Estações ignoradas**)

## Detalhe da estação

Toca numa estação para veres:

- Morada completa + horários
- Todos os tipos de combustível + preços (se reportados)
- Métodos de pagamento aceites (e um atalho para abrir a aplicação de pagamento)
- Programas de fidelização de marca aceites
- Histórico de preços (últimos 30 dias, se o teu telemóvel registou algum)
- Recomendação "melhor altura para abastecer" (após a fase de aprendizagem — ver [Histórico de Preços](User-pt-Price-History-And-Predictions))
- Avalia a estação (★ 1-5) — privado, privado-com-sincronização ou partilhado
- Adicionar aos favoritos
- Definir um alerta de preço

---

**Seguinte:** [Favoritos e Alertas →](User-pt-Favorites-And-Alerts)
