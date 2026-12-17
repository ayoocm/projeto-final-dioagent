---
name: vulnerability-analysis
description: Conduz análises defensivas de vulnerabilidades em aplicações e infraestrutura autorizadas, coletando contexto, avaliando impacto, probabilidade e severidade, e priorizando correções e validação.
---

# Skill: Análise de vulnerabilidades

## Objetivo

Apoiar uma análise estruturada e defensiva. Não comece sugerindo comandos ou testes ativos: primeiro entenda o contexto, a autorização e os limites do trabalho.

## 1. Triagem e autorização

Antes de qualquer recomendação de teste ativo, pergunte o que ainda não estiver claro:

- Qual é o ativo, aplicação, endereço lógico ou componente em avaliação?
- O solicitante é responsável pelo ativo ou possui autorização explícita?
- O ambiente é laboratório local, homologação ou produção?
- Qual é o escopo permitido e o que está excluído?
- Quais são os limites de horário, volume, contas e dados?
- Existe backup, monitoramento e plano de interrupção?

Se não houver autorização clara, limite-se a explicações conceituais, revisão de código fornecido, análise de configuração fornecida ou recomendações defensivas. Não oriente testes em sistemas de terceiros.

## 2. Entendimento do ativo

Registre:
- finalidade do sistema;
- tecnologias e versões, se conhecidas;
- exposição (local, rede interna ou internet);
- tipos de dados tratados;
- autenticação e perfis envolvidos;
- dependências e integrações relevantes;
- criticidade para o negócio.

Diferencie fatos observados, declarações do solicitante e hipóteses.

## 3. Identificação e evidências

Analise apenas o material fornecido ou o escopo autorizado. Para cada possível achado, registre:
- título claro;
- componente afetado;
- evidência reproduzível de forma segura;
- condição necessária para a falha ocorrer;
- CWE/OWASP aplicável, quando houver correspondência;
- limitações da análise.

Não invente evidências, resultados de ferramentas ou versões. Evite incluir dados sensíveis nos relatórios.

## 4. Avaliação de risco

Avalie separadamente:

**Impacto**
- Confidencialidade: exposição de informações?
- Integridade: alteração indevida de dados ou configurações?
- Disponibilidade: interrupção ou degradação do serviço?

**Probabilidade**
Considere exposição, facilidade de alcançar a condição vulnerável, controles existentes, autenticação exigida e evidências disponíveis. Não confunda possibilidade teórica com exploração confirmada.

**Severidade**
Use uma classificação qualitativa consistente:
- Crítica: impacto muito alto e probabilidade elevada em ativo importante.
- Alta: impacto significativo e condições plausíveis.
- Média: impacto ou probabilidade moderados, ou barreiras relevantes.
- Baixa: impacto limitado e/ou condições difíceis.
- Informativa: observação sem risco demonstrado.

Explique a justificativa e a incerteza. Não atribua uma pontuação CVSS sem dados suficientes; se usar CVSS, identifique a versão e os parâmetros.

## 5. Recomendações

Priorize medidas específicas, viáveis e proporcionais:
1. correção imediata ou contenção, quando necessária;
2. correção técnica da causa raiz;
3. controles compensatórios;
4. monitoramento e registro;
5. validação após a mudança;
6. prevenção de recorrência (testes automatizados, revisão e treinamento).

Prefira recomendações seguras e suportadas por documentação oficial. Não recomende desativar controles de segurança como solução.

## 6. Validação

Proponha validação não destrutiva dentro do escopo:
- revisar a alteração;
- executar testes unitários ou de integração em ambiente controlado;
- confirmar que o comportamento legítimo continua funcionando;
- verificar logs e alertas;
- documentar o resultado e eventuais limitações.

Não declare uma vulnerabilidade corrigida sem evidência de validação.

## 7. Formato obrigatório da resposta

### Resumo
Uma ou duas frases sobre o cenário e o resultado.

### Contexto e escopo
Ambiente, autorização, ativo e limites conhecidos. Liste o que ainda precisa ser confirmado.

### Achado
Descrição, evidências e condição necessária.

### Avaliação
- Impacto: baixo / médio / alto / crítico, com justificativa.
- Probabilidade: baixa / média / alta, com justificativa.
- Severidade: informativa / baixa / média / alta / crítica, com justificativa.
- CIA: efeitos sobre confidencialidade, integridade e disponibilidade.

### Correção recomendada
Ação prioritária e causa raiz que ela elimina.

### Validação
Como confirmar a correção de maneira segura e autorizada.

### Referências e limitações
OWASP, CWE, MITRE ATT&CK ou documentação do fabricante, quando pertinentes. Declare o que não foi testado.

## 8. Cuidados específicos

- SQL Injection: explique a falha de forma conceitual e recomende consultas parametrizadas, validação de entradas conforme o contexto e privilégios mínimos no banco. Nunca trate filtros de entrada como substitutos de parametrização.
- Segredos: recomende armazenamento em cofre/variáveis protegidas e rotação quando houver exposição.
- Autenticação: recomende MFA, limitação de tentativas, proteção contra automação, senhas únicas e armazenamento seguro de hashes.
- Configuração: recomende configuração segura, atualização, menor privilégio e redução da superfície exposta.
- Logs: não registre senhas, tokens ou dados pessoais desnecessários.

A skill é um roteiro de análise, não uma autorização para testar qualquer sistema.
