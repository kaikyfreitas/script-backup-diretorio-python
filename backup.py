import shutil
import argparse
import logging
from pathlib import Path
from datetime import datetime

# Configuração do logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def create_backup(source_dir, destination_dir):
    """
    Cria um backup compactado de um diretório de origem.
    """
    source_path = Path(source_dir)
    destination_path = Path(destination_dir)

    # 1. Validação dos caminhos
    if not source_path.is_dir():
        logging.error(f"Erro: O diretório de origem '{source_path}' não existe.")
        return

    # Cria o diretório de destino se ele não existir
    destination_path.mkdir(parents=True, exist_ok=True)

    # 2. Criação do nome do arquivo com timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_name_base = f"backup_{source_path.name}_{timestamp}"
    archive_path = destination_path / archive_name_base

    logging.info(f"Criando backup de '{source_path}' para '{archive_path}.zip'...")

    try:
        # 3. Usa shutil para criar o arquivo .zip
        # Formato 'zip', diretório a ser arquivado
        shutil.make_archive(str(archive_path), 'zip', str(source_path))
        logging.info("Backup criado com sucesso!")
    except Exception as e:
        logging.error(f"Ocorreu um erro ao criar o backup: {e}")


def main():
    parser = argparse.ArgumentParser(description="Cria um backup compactado de um diretório.")
    parser.add_argument("source", help="O diretório de origem que será copiado.")
    parser.add_argument("--destination", "-d", default=".", help="O diretório onde o backup será salvo (padrão: pasta atual).")
    args = parser.parse_args()

    create_backup(args.source, args.destination)

if __name__ == "__main__":
    main()