# 📊 Log Analyzer Tool (LP I - Projeto Final)

Uma ferramenta CLI baseada em Python projetada para ler, analisar e auditar arquivos de log de aplicações. Foi desenvolvida em grupo como o projeto final da disciplina de *Linguagem de Programação I* em 2023, obtendo uma **nota perfeita de 10/10**.

A ferramenta analisa um arquivo de log a partir do diretório `/Logs`, gera insights estatísticos para o usuário e mantém um histórico de buscas persistente e um arquivo de backup.

---

## 🛠️ Funcionalidades e Navegação do Menu

A aplicação processa métricas de log por meio de um menu interativo no terminal:

* **0. Limpar Terminal** — Limpa a tela para um espaço de trabalho limpo (`Main.py`).
* **1. Contagem de Usuários Ativos** — Verifica o número total de usuários únicos presentes nos logs (`Funcs/func_usuarios_ativos.py`).
* **2. Auditoria de Senhas** — Categoriza e conta as senhas por tipo: apenas numéricas, apenas alfabéticas ou alfanuméricas (`Funcs/func_tipo_senhas.py`).
* **3. Análise de Pico e Vale** — Identifica os dias com o maior e o menor tráfego de usuários (`Funcs/func_pico_e_vale.py`).
* **4. Ranking de Atividade de Usuários** — Identifica os usuários mais e menos ativos (`Funcs/func_atividade_usuarios.py`).
* **5. Média de Sessão por Usuário** — Calculates o tempo médio de login mapeado por usuário individual (`Funcs/func_media_usuario.py`).
* **6. Média Global de Sessão** — Calcula o tempo médio geral de login em todo o conjunto de dados (`Funcs/func_media_total.py`).
* **7. Histórico de Buscas** — Realiza buscas em dados de sessões anteriores (`Funcs/func_busca.py`).
* **8. Backup de Logs** — Cria duplicatas compactadas ou datadas dos arquivos de log (`Funcs/func_backup.py`).
* **9. Sair** — Fecha a aplicação com segurança (`Main.py`).

---

## 📂 Arquitetura de Arquivos e Testes

```
LP_ProjetoFinal/
│   Main.py
│   README.md
│   LEIAME.md
│
├───Backups/          # Arquivos de backup gerados automaticamente (Duplicatas usam o rastreamento '-n')
├───Buscas/           # Arquivos de texto exportados dos resultados de busca (DD-MM-YYYY_Function.txt)
├───Funcs/            # Funções Python modulares de backend
│       func_atividade_usuarios.py
│       func_backup.py
│       func_busca.py
│       func_conversor.py
│       func_historiador.py
│       func_media_total.py
│       func_media_usuario.py
│       func_navegar.py
│       func_pico_e_vale.py
│       func_tipos_senhas.py
│       func_usuarios_ativos.py
│       __init__.py
└───Logs/
        historico.txt # Arquivo de histórico do usuário (tipo append-only)
        log.txt       # Log de avaliação principal fornecido pelo professor
        log2.txt      # Um log complexo e de alto volume gerado via ChatGPT para testes adicionais
```

> 💡 **Dica de Teste:** Para testar diferentes variações de log, basta atualizar a variável `nome_arquivo` na linha 18 do `Main.py`.

---

## 👥 Desenvolvimento e Liderança de Equipe

### Colaboradores e Contribuições

* **Leonardo Aleixo Manhães (Líder do Projeto)**
    * Design da arquitetura e implementação do menu principal (`Main.py`, `func_navegar.py`).
    * Desenvolvimento de funcionalidades (`func_usuarios_ativos.py`, `busca.py`, `backup.py`).
    * Revisão de código (code review), automação de testes e refatoração de scripts.
    * Retrabalho de funcionalidades (`func_media_usuario.py`, `func_media_total.py`, `func_pico_e_vale.py`).

* **Célio Soares** - Implantação da suíte de testes e `func_tipo_senhas.py`.
* **Adrian Lucas Ferreira** - Desenvolvedor (`func_atividade_usuarios.py`).
* **Pedro Henrique Castro** - Desenvolvedor (`func_media_usuario.py`, `func_media_total.py`).
* **Vitor Emanuell Rocha** - Desenvolvedor (`func_pico_e_vale.py`).

### Processo de Engenharia e Insights

Como líder do projeto, Leonardo inicializou a estrutura base do `Main.py` usando funções abstratas (placeholders) para construir um esqueleto funcional. As tarefas foram atribuídas aos membros da equipe com base em seus níveis de conforto técnico. Diretrizes estritas foram estabelecidas, exigindo documentação clara no próprio código (inline) e restringindo ferramentas de geração automatizada de código apenas para fins de estudo.

Durante os testes de integração, alguns componentes exigiram forte refatoração e ajustes lógicos para serem mesclados com sucesso ao framework de execução principal. Leonardo interveio para reescrever a lógica subjacente dos módulos de análise de pico de tráfego e de médias de sessão para atender aos padrões de desempenho.

A base de código resultante foi selecionada como uma das duas melhores entregas de destaque na turma, marcada por um tratamento de erros rigoroso e atenção aos detalhes.

---

## 🚀 Como Executar

1. Clone este repositório.
2. Navegue até o diretório do projeto: `cd LP_ProjetoFinal`
3. Execute o script principal: `python Main.py`