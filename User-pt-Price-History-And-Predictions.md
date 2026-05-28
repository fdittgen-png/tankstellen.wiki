# Histórico de preços e previsões

## O que a aplicação regista

Cada vez que pesquisas uma estação, a aplicação regista o preço atual localmente no teu telemóvel. Com o tempo, isto constrói um **histórico de preços de 30 dias** por estação.

Nenhum dado de preço é enviado para qualquer sítio. A gravação acontece apenas no teu dispositivo.

**Deduplicação:** apenas um registo por estação por hora. Se pesquisares a mesma estação cinco vezes em 10 minutos, o histórico só recebe uma entrada.

**Retenção:** registos com mais de 30 dias são automaticamente eliminados.

## Ver o histórico

Abre uma página de detalhe de estação. Abaixo do bloco do preço atual verás:

- **Gráfico horário** — preço médio para cada hora do dia, com base nos últimos 30 dias
- **Gráfico do dia da semana** — preço médio para cada dia da semana
- **Min / Máx / Média / Tendência** — estatísticas resumo

A hora/dia **mais barata** é destacada a verde, a mais cara a vermelho.

## Recomendação "Melhor hora para abastecer"

Se a aplicação observou alterações de preço suficientes irá apresentar um banner como:

> 💡 **Os preços normalmente descem terça-feira 18:00–20:00** — poupa ~3,2 c/L

Esta é uma recomendação simples e honesta baseada no padrão do teu histórico, não uma previsão do futuro.

## A fase de aprendizagem

Para evitar dar conselhos ruidosos ou enganadores, a recomendação só aparece depois de a aplicação ter visto **pelo menos 10 registos de preço** dessa estação nos últimos 30 dias. Abaixo desse limite o banner fica oculto.

Quanto tempo até o banner aparecer?

- Se pesquisas esta estação **frequentemente** (diariamente ou a partir dos favoritos), espera ~10 dias.
- Se a estação faz também parte de um **alerta de preço**, a tarefa em segundo plano regista preços a cada 30–60 minutos — a fase de aprendizagem completa-se em poucas horas.
- Se a estação não é nem favorita nem tem alerta, os registos só acontecem quando a pesquisas manualmente — pode demorar semanas.

**Dica:** adiciona uma estação aos favoritos ou define um alerta para acelerar a fase de aprendizagem.

## Porque não há banner para o meu favorito?

Razões mais comuns:

1. **Ainda não há histórico suficiente** — aguarda que a tarefa em segundo plano complete várias execuções.
2. **Os preços não variaram de forma significativa** — se a diferença máximo-mínimo nos 30 dias for inferior a 0,1 c/L, nenhuma recomendação é mostrada (não valeria a pena agir sobre ela).
3. **A estação só tem um tipo de combustível registado** — o banner por tipo de combustível precisa de pelo menos 10 amostras desse combustível.

## O que o algoritmo *não* faz

Divulgação honesta:

- **Não é uma previsão**. Não prevê o preço de amanhã; resume o que aconteceu nos últimos 30 dias.
- **Não tem consciência** do tempo nem do mercado petrolífero.
- **Não usa** dados de outros utilizadores. O teu telemóvel, o teu histórico.

Se queres uma verdadeira previsão de mercado, segue as notícias de preços de combustível do teu país. O trabalho da aplicação aqui é identificar padrões **nos teus dados locais** — por exemplo, o aumento regional da segunda-feira de manhã.

## Exportar

Vai a **Definições → Dados → Exportar histórico de preços** para obteres um CSV de cada registo: estação, combustível, preço, carimbo temporal. O ficheiro é guardado na pasta pública **Transferências** do dispositivo para qualquer gestor de ficheiros o conseguir abrir.

---

**Ver também:** [Encontrar estações](User-pt-Finding-Stations) · [Favoritos e alertas](User-pt-Favorites-And-Alerts)
**Seguinte:** [Privacidade, perfis e sincronização →](User-pt-Privacy-Profiles-Sync)
