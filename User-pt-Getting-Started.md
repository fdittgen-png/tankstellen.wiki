# Primeiros Passos

## 1. Instalar

Instala o Tankstellen a partir da [Google Play Store](https://play.google.com/store/apps/) ou transfere um APK de versão a partir de [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).

**Android mínimo:** 7.0 (API 24). **Alvo:** Android 15.

iOS está planeado, mas ainda não está disponível.

## 2. Primeiro arranque — consentimento

No primeiro arranque, vês um ecrã de consentimento:

- **Permissão de localização** — necessária para encontrar estações de serviço perto de ti. Escolhe *Enquanto usas a aplicação*. Podes usar um código postal em alternativa, se preferires nunca partilhar GPS.
- **Notificações** — necessárias apenas se quiseres alertas de preço.
- **Diagnóstico** — opcional. Nada é enviado a menos que toques explicitamente em *Reportar problema*.

Se recusares a localização, ainda podes pesquisar por código postal ou escolher uma cidade no mapa.

## 3. Escolhe o teu país

A aplicação deteta automaticamente o teu país a partir do sistema. Se a deteção estiver errada, vai a **Definições → País** e escolhe o correto. A lista mostra apenas países com uma API de preços funcional.

Mudar de país limpa os dados das estações em cache para obteres resultados atualizados para o novo país.

## 4. Chaves de API (apenas Alemanha)

A maioria dos países funciona sem configuração. A **Alemanha** requer uma chave de API gratuita porque o serviço Tankerkoenig tem limite de pedidos por utilizador.

- Abre [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Clica em *Get an API key* e preenche o (curto) formulário
- Copia a chave — tem este aspeto: `00000000-0000-0000-0000-000000000002`
- Na aplicação: **Definições → Chaves de API → Alemanha** → cola → *Guardar*

A chave é armazenada no Android Keystore (cifragem suportada por hardware) e nunca é enviada para qualquer lado exceto para a API do Tankerkoenig.

## 5. A tua primeira pesquisa

Abre o separador **Pesquisa**. Tens três modos:

- **Nas proximidades** — usa GPS, mostra estações dentro do raio que escolheres
- **Por código postal** — introduz um código postal, escolhe o tipo de combustível, define o raio
- **Por cidade** — introduz o nome de uma cidade, escolhe entre as sugestões

Toca em *Pesquisar*. Obténs uma lista de estações ordenadas por preço (mais barato primeiro). Toca em qualquer estação para veres detalhes, horários, pagamentos aceites e obter direções.

## 6. Personalizar o ecrã inicial

Vai a **Definições → Ecrã de entrada**. Podes escolher o que abre quando tocas no ícone da aplicação:

- **Mais barato nas proximidades** (predefinição) — pesquisa instantânea com os teus últimos critérios
- **Estação mais próxima** — resultado único, rota mais rápida
- **Favoritos** — diretamente para as estações guardadas
- **Mapa** — mapa completo com marcadores agrupados

## 7. Unidades

Em **Definições → Unidades** podes escolher como são mostradas distâncias, volumes e preços. As predefinições dependem do país: métrico (km, L, €/L) na Europa continental; imperial (mi, gal) quando apropriado.

---

**Seguinte:** [Encontrar Estações de Serviço →](User-pt-Finding-Stations)
