# Histórico de Preços e Previsões

## O que a aplicação regista

Cada vez que pesquisas uma estação, a aplicação regista o preço atual localmente no teu telemóvel. Com o tempo, isto constrói um **histórico de preços de 30 dias** por estação.

Nenhum dado de preço é enviado para lado nenhum. O registo acontece apenas no teu dispositivo.

**Desduplicação:** apenas um registo por estação por hora. Se pesquisares a mesma estação cinco vezes em 10 minutos, o histórico só recebe uma entrada.

**Retenção:** registos com mais de 30 dias são automaticamente eliminados.

## Ver o histórico

Abre uma página de detalhe de estação. Abaixo do bloco do preço atual, vês:

- **Gráfico horário** — preço médio para cada hora do dia, com base nos últimos 30 dias
- **Gráfico por dia da semana** — preço médio para cada dia da semana
- **Mín / Máx / Média / Tendência** — estatísticas resumo

A hora/dia **mais barato** é destacado a verde, o mais caro a vermelho.

## Recomendação "melhor altura para abastecer"

Se a aplicação vir alterações de preço suficientes, vai mostrar um banner como:

> 💡 **Os preços geralmente descem à terça-feira entre as 18:00 e as 20:00** — poupa ~3,2 c/L

Esta é uma recomendação simples e honesta baseada no padrão do teu histórico, não uma previsão do futuro.

## A fase de aprendizagem

Para evitar dar conselhos ruidosos ou enganadores, a recomendação só aparece quando a aplicação tiver visto **pelo menos 10 registos de preço** para essa estação nos últimos 30 dias. Abaixo desse limite o banner permanece oculto.

Quanto tempo até o banner aparecer?

- Se pesquisares esta estação **frequentemente** (diariamente ou a partir de favoritos), espera ~10 dias.
- Se a estação também fizer parte de um **alerta de preço**, a tarefa em segundo plano regista preços a cada 30–60 minutos — a fase de aprendizagem completa-se em poucas horas.
- Se a estação não for favorita nem tiver alerta, os registos acontecem apenas quando a pesquisas manualmente — pode demorar semanas.

**Dica:** adiciona uma estação aos favoritos ou define um alerta para acelerar a fase de aprendizagem.

## Porque não há banner para o meu favorito?

Razões mais comuns:

1. **Ainda não há histórico suficiente** — espera que a tarefa em segundo plano complete várias execuções.
2. **Os preços não variaram significativamente** — se a diferença máx-mín ao longo dos 30 dias for inferior a 0,1 c/L, não é mostrada recomendação (não valeria a pena agir).
3. **A estação só tem um tipo de combustível registado** — o banner por tipo de combustível precisa de pelo menos 10 amostras desse combustível.

## O que o algoritmo *não* faz

Divulgação honesta:

- **Não é uma previsão**. Não prevê o preço de amanhã; resume o que aconteceu nos últimos 30 dias.
- **Não tem em conta o tempo nem o mercado petrolífero**.
- **Não** usa dados de outros utilizadores. O teu telemóvel, o teu histórico.

Se queres uma verdadeira previsão de mercado, acompanha as notícias sobre preços de combustível no teu país. A tarefa da aplicação aqui é detetar padrões **nos teus dados locais** — por exemplo, a margem de segunda-feira de manhã na tua região.

## Exportar

Vai a **Definições → Dados → Exportar histórico de preços** para obter um CSV de cada registo: estação, combustível, preço, carimbo de tempo. Útil se quiseres construir a tua própria análise.

---

**Seguinte:** [Privacidade, Perfis e Sincronização →](User-pt-Privacy-Profiles-Sync)
