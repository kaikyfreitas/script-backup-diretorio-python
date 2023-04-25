# Script de Backup de Diretórios com Python

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)

Uma ferramenta de automação de linha de comando que cria um backup compactado (`.zip`) de um diretório especificado. O nome do arquivo de backup inclui um timestamp (data e hora), permitindo o versionamento e o armazenamento de múltiplos backups.

## ✨ Features

-   **Compressão em `.zip`:** Utiliza a biblioteca `shutil` do Python para criar arquivos zip de forma eficiente.
-   **Timestamp Automático:** Adiciona a data e a hora exatas ao nome de cada arquivo de backup, facilitando a organização (ex: `backup_meus_documentos_2025-09-14_16-47-35.zip`).
-   **Controle via Linha de Comando:** Utiliza `argparse` para que o usuário possa especificar o diretório de origem e, opcionalmente, o diretório de destino.
-   **Criação de Pastas:** O diretório de destino é criado automaticamente se não existir.
-   **Validação:** Verifica se o diretório de origem existe antes de iniciar o processo.

## 📦 Instalação

Este script não requer a instalação de pacotes externos.
1.  Clone o repositório e configure o ambiente virtual:
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd script-backup-diretorio-python
    python -m venv venv
    .\venv\Scripts\Activate
    ```
2.  Crie uma pasta para testar, por exemplo, `minha_pasta_importante`, e adicione alguns arquivos a ela.

## ▶️ Como Executar

Use o terminal, com o ambiente virtual ativo, para rodar o script.

### Uso Básico
Cria um backup da pasta `minha_pasta_importante` e salva o `.zip` na pasta atual.
```bash
python backup.py minha_pasta_importante