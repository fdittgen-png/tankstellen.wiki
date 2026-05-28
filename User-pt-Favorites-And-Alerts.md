# Favoritos e alertas de preço

## Favoritos

Marca qualquer estação como favorita tocando no ícone ★ no ecrã de detalhe da estação ou num cartão de resultado de pesquisa.

O separador **Favoritos** mostra todas as tuas estações guardadas com preços em direto. Os preços atualizam-se automaticamente quando abres o separador (respeitando a cache de 5 minutos da API).

### O que é guardado
Cada favorito guarda o ID da estação, os seus dados completos (morada, comodidades, pagamentos aceites, etc.) e os preços mais recentes. Desta forma os favoritos funcionam **offline** — os últimos preços conhecidos aparecem mesmo sem ligação à rede.

### Ordenação
- Por preço (mais baratos primeiro, predefinição)
- Por distância de ti
- Alfabética

### Ações por deslize

Num cartão de favorito:

- **Deslizar para a direita** — abrir na tua aplicação de navegação
- **Deslizar para a esquerda** — remover dos favoritos (com snackbar de desfazer)

### Layout dividido para paisagem e tablet

Em telemóveis em retrato, Favoritos e Alertas de preço vivem atrás de um seletor de separadores no topo do ecrã. Em **telemóveis em paisagem** e em **qualquer dispositivo com mais de 600 dp de largura** (a maioria dos tablets), os dois painéis aparecem **lado a lado** com um divisor vertical — favoritos à esquerda, alertas à direita. Sem necessidade de alternar separadores.

Isto aplica-se tanto a favoritos de estações de combustível como de carregamento EV; o painel direito mantém a lista de alertas em qualquer caso.

### Sincronização entre dispositivos

Se ativares o **TankSync** (vê [Privacidade, perfis e sincronização](User-pt-Privacy-Profiles-Sync)), os teus favoritos são espelhados entre dispositivos. A sincronização é local-first: as tuas alterações locais ganham sempre em caso de conflito. O TankSync é **opt-in**; nada é carregado até ativares o interruptor.

## Alertas de preço

Um alerta é uma regra como "notifica-me quando o E10 na estação X descer abaixo de €1,65/L". Podes criar um a partir de qualquer página de detalhe de estação.

### Criar um alerta

1. Toca em **Definir alerta** no detalhe da estação.
2. Escolhe o **tipo de combustível**.
3. Define o preço **limite**.
4. Opcionalmente: **ativo entre** horas (ex.: apenas dias úteis 7–9).
5. Guarda.

### Como os alertas são verificados

A aplicação executa uma tarefa em segundo plano:

- A cada **30 minutos** se o telemóvel estiver a carregar
- A cada **1 hora** caso contrário
- Apenas quando o telemóvel tem ligação à rede

A tarefa em segundo plano obtém preços em direto para todas as estações onde tens alertas, compara cada um com o limite e, se algum preço descer abaixo, dispara uma **notificação local**. Toca na notificação para saltar para o detalhe da estação.

### Impacto na bateria

A verificação são alguns KB de tráfego de rede, corre numa janela de fundo gerida pelo SO e respeita o modo Doze. O custo esperado em bateria é negligenciável (< 0,5 % por dia).

### Parar de receber alertas

Abre **Definições → Alertas**, ou desliza para a esquerda no cartão do alerta para o eliminar. Também podes pausar um alerta (alternar) sem o eliminar.

### Notas e dicas

- **Os alertas não usam GPS** — apenas as coordenadas em cache da estação.
- Os limites são por **tipo de combustível**. Uma única estação pode ter vários alertas (um para E10, outro para Diesel).
- Se desativaste as notificações ao nível do sistema, o interruptor na aplicação não vai disparar. Reativa em **Definições Android → Apps → Tankstellen → Notificações**.

---

**Ver também:** [Encontrar estações](User-pt-Finding-Stations) · [Histórico de preços e previsões](User-pt-Price-History-And-Predictions)
**Seguinte:** [Planeamento de rota →](User-pt-Route-Planning)
