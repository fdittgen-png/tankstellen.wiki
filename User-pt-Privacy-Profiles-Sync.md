# Privacidade, Perfis e Sincronização

## Privacidade por omissão

O Tankstellen coloca a privacidade em primeiro lugar. Significado concreto:

- **Sem Google Play Services.** Sem Firebase. Sem Google Analytics.
- **Sem SDKs de rastreamento de terceiros.** Verifica o `pubspec.yaml` no código-fonte — zero dependências de analítica.
- **Sem conta obrigatória.** A aplicação funciona totalmente sem registo.
- **Sem recolha de dados.** Nada sai do teu telemóvel a menos que ativas explicitamente a sincronização ou toques em "Reportar problema".
- **Código aberto.** Licença MIT. Verifica a afirmação de privacidade tu mesmo.

## Que dados estão no teu telemóvel

Tudo o que a aplicação usa é armazenado localmente em bases de dados Hive cifradas:

| Box | Conteúdo | Cifrada? |
|---|---|---|
| `settings` | Configuração da aplicação, país, idioma, unidades | Sim (AES) |
| `profiles` | Os teus perfis de pesquisa | Sim |
| `favorites` | Estações guardadas + os seus dados | Sim |
| `cache` | Respostas de API em cache, itinerários | Sim |
| `priceHistory` | Registos locais de preço de 30 dias | Sim |
| `alerts` | As tuas regras de alerta de preço | Sim |
| `obd2Baselines` | Bases de consumo por veículo | Não (sem PII) |
| `obd2TripHistory` | Registos de viagens OBD2 | Não (sem PII) |

As chaves de API (Alemanha, OpenChargeMap, Supabase) são armazenadas no Android Keystore (suporte de hardware), não em Hive.

## Permissões explicadas

| Permissão | Porquê | Posso recusar? |
|---|---|---|
| **Localização** (enquanto em uso) | Pesquisa nas proximidades, partida de rota | Sim — usa código postal em alternativa |
| **Bluetooth Scan + Connect** | Emparelhar adaptador OBD2 | Sim — OBD2 é opcional |
| **Notificações** | Alertas de preço | Sim — os alertas não dispararão |
| **Câmara** | Digitalização OCR do visor da bomba | Sim — escreve manualmente |
| **Internet** | Chamadas de API para preços | Obrigatória |

A aplicação **nunca** pede localização em segundo plano.

## Perfis

Um **perfil** é um conjunto de preferências: país, tipo de combustível predefinido, raio, ecrã de entrada, unidades, comodidades preferidas, veículo. Usa perfis se mudas de contexto frequentemente:

- "Casa" — Alemanha, E10, raio de 10 km, favoritos como entrada
- "Deslocação para o trabalho" — França, Diesel, raio de 25 km, mais barato como entrada
- "Férias" — Espanha, E95, mapa como entrada, filtro Apple Pay ligado

Muda de perfis em **Definições → Perfis** ou através do chip de perfil no canto superior direito.

Tens sempre pelo menos um perfil — a aplicação cria um predefinido no primeiro arranque.

## TankSync (sincronização na nuvem opcional)

O TankSync é um backend **opcional** em Supabase que espelha os teus favoritos, alertas, estações ignoradas e avaliações entre dispositivos. É de adesão voluntária. Desativado = nada sai do teu telemóvel.

### Duas formas de o usar

1. **Instância comunitária** — um projeto Supabase partilhado mantido pela comunidade. Autenticação anónima. Configuração simples.
2. **Auto-hospedada** — implementa a tua própria instância Supabase (o schema SQL + Edge Functions estão no repositório). Mantens a **total propriedade dos dados** e não há qualquer terceiro envolvido.

### Configuração

**Definições → TankSync → Ativar**. Depois:

- **Comunidade:** digitaliza o código QR da wiki ou cola o URL + anon key manualmente.
- **Auto-hospedada:** cola o URL do teu projeto + anon key.

A anon key é armazenada no Android Keystore.

### O que é sincronizado

- Favoritos (estações)
- Alertas de preço
- Estações ignoradas
- Avaliações (com flag de privacidade por avaliação: local / sincronizado-privado / partilhado publicamente)

### Resolução de conflitos

**O local ganha sempre.** Se alterares um favorito em dois telemóveis em simultâneo, a última escrita em cada telemóvel é canónica para esse telemóvel. A sincronização adiciona/altera mas nunca apaga silenciosamente — apenas a tua ação de eliminação explícita dispara uma eliminação no servidor.

## Exportação e reposição de dados

**Definições → Dados**:

- **Exportar todos os dados** → um único JSON que podes arquivar
- **Exportar histórico de preços** → CSV
- **Repor aplicação** → apaga cada box local e limpa o armazenamento seguro. Irreversível.

## Direitos ao abrigo do RGPD

Como nenhum dado pessoal sai da aplicação por omissão, o direito ao apagamento do RGPD é cumprido através da desinstalação ou via **Repor aplicação**. Se usares o TankSync, vai a **Definições → TankSync → Eliminar conta** para apagar os teus dados do lado do servidor antes de desinstalar.

Consulta [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) para a política de privacidade completa.

---

**Seguinte:** [Resolução de Problemas e FAQ →](User-pt-Troubleshooting-FAQ)
