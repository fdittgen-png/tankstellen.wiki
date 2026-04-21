# Registo de Consumo e OBD2

A metade "Condução inteligente" do slogan. Cada litro que não queimas é dinheiro poupado e CO₂ evitado.

## Registo de abastecimentos

No separador **Consumo** (ativa-o em **Definições → Mostrar consumo**), toca em **➕ Adicionar abastecimento**. Introduz:

- **Data** (automático = agora)
- **Veículo** — combustão ou EV, do teu perfil de veículo
- **Tipo de combustível**
- **Litros / kWh**
- **Custo total**
- **Leitura do conta-quilómetros**
- Opcional: **estação de serviço**, **notas**

A aplicação calcula:

- **L/100 km** (ou MPG, dependendo das tuas unidades)
- **€/L**
- **€/100 km**
- **CO₂ por viagem** (usando o fator oficial de combustão do teu combustível)

## Eco-score por abastecimento

A partir da v5.0, cada abastecimento recebe um distintivo que compara os teus **L/100 km** com uma média móvel dos teus últimos três abastecimentos do mesmo combustível:

| Diferença | Distintivo | Significado |
|---|---|---|
| ≥ 3 % **melhor** | 🟢 A melhorar | Gastaste notavelmente menos que a tua base |
| dentro de ±3 % | ⚪ Estável | Mais ou menos o habitual |
| ≥ 3 % **pior** | 🟠 A piorar | Gastaste mais — verifica a pressão dos pneus, estilo de condução, tempo frio, bagageiro de tejadilho |

**Fase de aprendizagem**: o distintivo só aparece depois de teres pelo menos 4 abastecimentos do mesmo tipo de combustível, para que a média móvel seja significativa.

## OCR do visor da bomba

Em vez de escrever, toca no botão **📷 Digitalizar** e aponta a câmara ao visor da bomba. A aplicação lê os dígitos de 7 segmentos e preenche previamente:

- Litros abastecidos
- Custo total
- Preço por litro
- Número da bomba (se mostrado)

Funciona melhor com um telemóvel estável, boa iluminação e enquadramento horizontal. Se algum valor parecer errado, toca para editar — a digitalização é um atalho, não um bloqueio.

## Adaptador OBD2

Um **adaptador OBD2** é um pequeno dispositivo que se liga à porta de diagnóstico do teu automóvel (geralmente por baixo do tablier) e expõe dados do motor em tempo real por Bluetooth: RPM, velocidade, débito de combustível, MAF, carga do motor e o **conta-quilómetros** preciso.

### Adaptadores suportados

O Tankstellen reconhece automaticamente estes adaptadores:

- **vLinker FS** (Bluetooth Classic SPP) — recomendado, barato, fiável
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, padrão de ouro, mais caro)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **ELM327 genérico** (BLE ou Classic) — clones baratos

Qualquer adaptador compatível com ELM327 deverá funcionar; modelos específicos são detetados automaticamente para que a aplicação possa aplicar os atrasos de inicialização certos.

### Emparelhar um adaptador

1. Coloca a ignição do carro na posição "on" (motor a trabalhar ou chave em run).
2. Liga o adaptador à porta OBD2.
3. No Tankstellen, vai a **Consumo → Adicionar abastecimento → Conta-quilómetros via OBD2** (ou **Definições → OBD2 → Emparelhar**).
4. Concede as permissões **Bluetooth Scan** e **Bluetooth Connect** quando pedido (Android 12+). No Android mais antigo concedes **Localização** — é um requisito do SO, não uma escolha de rastreamento.
5. Aguarda ~8 segundos pela pesquisa. A lista mostra cada adaptador compatível que encontrar.
6. Toca no teu adaptador para ligar. A aplicação executa o handshake de inicialização ELM327 (ATZ, ATE0, ATL0, ATH0, ATSP0) e confirma.

### O que a aplicação lê

Uma vez ligada, a aplicação pode consultar:

- **Conta-quilómetros** — tenta o PID padrão A6, recorre ao PID 31 e ao Mode 22 do fabricante (baseado em VIN) se o teu carro não expuser A6
- **Velocidade** (km/h), **RPM**, **carga do motor %**, **acelerador %**
- **Débito instantâneo de combustível** (L/h) — via PID 5E, ou derivado de MAF (fluxo de ar em massa) se indisponível
- **Nível de combustível %**

### Quando usá-lo

- **Registar um abastecimento** — toca em **Ler conta-quilómetros** para não teres de olhar para o tablier
- **Registo de viagem** *(planeado)* — uma sessão ao vivo que regista velocidade/RPM/débito de combustível para construir um resumo detalhado da viagem

### Problemas de ligação

Se a pesquisa não mostrar nada:

- Ignição do carro desligada → liga-a.
- Adaptador sem energia → o LED azul deve estar fixo. Volta a encaixá-lo.
- Bluetooth desligado no telemóvel → liga-o.
- ELM327 clone antigo precisa de um atraso de inicialização mais longo → espera 30 s, volta a tentar.

Se a pesquisa encontrar o adaptador mas a ligação falhar com "**Unresponsive**": tenta uma porta de combustível diferente (alguns carros têm duas), ou gira a ignição até "engine start" por um momento.

Vê [Resolução de Problemas](User-pt-Troubleshooting-FAQ) para mais correções.

---

**Seguinte:** [Histórico de Preços e Previsões →](User-pt-Price-History-And-Predictions)
