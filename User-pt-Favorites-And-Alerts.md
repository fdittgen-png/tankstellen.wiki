# Favoritos e Alertas de Preço

## Favoritos

Marca qualquer estação como favorita tocando no ícone ★ no ecrã de detalhe da estação ou num cartão de resultado de pesquisa.

O separador **Favoritos** mostra todas as estações guardadas com preços em tempo real. Os preços atualizam-se automaticamente quando abres o separador (respeitando a cache de API de 5 minutos).

### O que é guardado
Cada favorito armazena o ID da estação, os dados completos (morada, comodidades, pagamentos aceites, etc.) e os preços mais recentes. Assim, os favoritos funcionam **offline** — os últimos preços conhecidos são mostrados mesmo sem ligação à rede.

### Ordenação
- Por preço (mais barato primeiro, predefinição)
- Por distância até ti
- Alfabética

### Ações de deslizar

Num cartão de favorito:

- **Deslizar para a direita** — abre na tua aplicação de navegação
- **Deslizar para a esquerda** — remover dos favoritos (com snackbar para anular)

### Sincronização entre dispositivos

Se ativares o **TankSync** (ver [Privacidade, Perfis e Sincronização](User-pt-Privacy-Profiles-Sync)), os teus favoritos ficam espelhados entre dispositivos. A sincronização é local-first: as tuas alterações locais ganham sempre em caso de conflito.

## Alertas de Preço

Um alerta é uma regra como "notifica-me quando o E10 na estação X descer abaixo de 1,65 €/L". Podes criar um a partir de qualquer página de detalhe de estação.

### Criar um alerta

1. Toca em **Definir alerta** no detalhe da estação.
2. Escolhe o **tipo de combustível**.
3. Define o preço **limite**.
4. Opcional: **ativo entre** horas (por exemplo, só em dias úteis das 7 às 9).
5. Guarda.

### Como os alertas são verificados

A aplicação executa uma tarefa em segundo plano:

- A cada **30 minutos** se o telemóvel estiver a carregar
- A cada **1 hora** caso contrário
- Apenas quando o telemóvel tem ligação à rede

A tarefa em segundo plano obtém os preços em tempo real para todas as estações com alertas, compara cada um com o limite e, se algum preço descer abaixo, dispara uma **notificação local**. Toca na notificação para saltar para o detalhe da estação.

### Impacto na bateria

A verificação é alguns KB de tráfego de rede, corre num intervalo em segundo plano gerido pelo sistema e respeita o modo Doze. O custo esperado para a bateria é insignificante (< 0,5% por dia).

### Parar de receber alertas

Abre **Definições → Alertas**, ou desliza para a esquerda no cartão do alerta para o apagar. Também podes pausar um alerta (alternância) sem o eliminar.

### Notas e dicas

- **Os alertas não usam GPS** — apenas as coordenadas em cache da estação.
- Os limites são por **tipo de combustível**. Uma única estação pode ter vários alertas (um para E10, outro para Diesel).
- Se desativaste as notificações ao nível do sistema, a alternância na aplicação não dispara. Reativa em **Definições Android → Aplicações → Tankstellen → Notificações**.

---

**Seguinte:** [Planeamento de Rota →](User-pt-Route-Planning)
