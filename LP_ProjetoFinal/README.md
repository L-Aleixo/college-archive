# 📊 Log Analyzer Tool (LP I - Final Project)

A Python-based CLI tool designed to parse, analyze, and audit application log files. This was developed in a group as the final project for the *Linguagem de Programação I* (Programming Language 1) class in 2023, earning a perfect **10/10 score**.

The tool reviews a log file from the `/Logs` directory, generates statistical insights for the user, and maintains a persistent search history and backup archive.

---

## 🛠️ Features & Menu Navigation

The application processes log metrics via an interactive terminal menu:

* **0. Clear Terminal** — Wipes the screen for a clean workspace (`Main.py`).
* **1. Active User Count** — Checks the total number of unique users featured in the logs (`Funcs/func_usuarios_ativos.py`).
* **2. Password Auditing** — Categorizes and counts passwords by type: numeric-only, alphabetic-only, or alphanumeric (`Funcs/func_tipo_senhas.py`).
* **3. Peak & Trough Analysis** — Identifies days with the highest and lowest user traffic (`Funcs/func_pico_e_vale.py`).
* **4. User Activity Ranking** — Identifies the most and least active users (`Funcs/func_atividade_usuarios.py`).
* **5. Per-User Average Session** — Calculates average login times mapped per individual user.(`Funcs/func_media_usuario.py`)
* **6. Global Average Session** — Calculates the overall average login time across the entire dataset (`Funcs/func_media_total.py`).
* **7. History Search** — Searches through past session data (`Funcs/func_busca.py`).
* **8. Backup Logs** — Creates compressed or dated archive duplicates of log files (`Funcs/func_backup.py`).
* **9. Exit** — Safely closes the application (`Main.py`).

---

## 📂 File Architecture & Testing

```
LP_ProjetoFinal/
│   Main.py
│   README.md
│   LEIAME.md
│
├───Backups/          # Auto-generated backup files (Duplicates use '-n' tracking)
├───Buscas/           # Exported text files of search results (DD-MM-YYYY_Function.txt)
├───Funcs/            # Modular backend Python functions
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
        historico.txt # Append-only user history file
        log.txt       # Core evaluation log provided by the professor
        log2.txt      # A complex, high-volume log generated via ChatGPT for further testing
```

> 💡 **Testing Tip:** To test different log variations, simply update the `nome_arquivo` variable on line 18 of `Main.py`.

---

## 👥 Development & Team Leadership

### Collaborators & Contributions

* **Leonardo Aleixo Manhães (Project Lead)**
    * Architecture design & core menu implementation (`Main.py`, `func_navegar.py`).
    * Feature development (`func_usuarios_ativos.py`, `busca.py`, `backup.py`).
    * Code review, testing automation, and script refactoring.
    * Feature rework (`func_media_usuario.py`, `func_media_total.py`, `func_pico_e_vale.py`)

* **Célio Soares** - Testing suite deployment & `func_tipo_senhas.py`.
* **Adrian Lucas Ferreira** - Developer (`func_atividade_usuarios.py`).
* **Pedro Henrique Castro** - Developer (`func_media_usuario.py`, `func_media_total.py`).
* **Vitor Emanuell Rocha** - Developer (`func_pico_e_vale.py`).

### Engineering Process & Insights

As the project lead, Leonardo initialized the baseline structure of `Main.py` using abstract placeholder functions to build a functional skeleton. Tasks were assigned out to team members based on their technical comfort levels. Strict guidelines were established requiring clear inline documentation and restricting automated code generation tools to studying purposes only.

During integration testing, some components required heavy refactoring and logic adjustments to successfully merge with the primary runtime framework. Leonardo stepped in to rewrite the underlying logic for the peak-traffic analysis and session-averaging modules to meet performance standards.

The resulting codebase was selected as one of the top two standout submissions in the class, marked by strict error handling and attention to detail.

---

## 🚀 How to Run

1. Clone this repository.
2. Navigate to the project directory: `cd LP_ProjetoFinal`
3. Execute the main script: `python Main.py`