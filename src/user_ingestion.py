from pathlib import Path
import csv
import json
import logging
from datetime import datetime, timezone
from collections import Counter

# Configuración logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


DATA_DIR = Path("data")
INPUT_FILE = DATA_DIR / "users.csv"
OUTPUT_FILE = DATA_DIR / "users_metrics.json"


def load_users_from_csv(path: Path) -> list[dict]:
    if not path.exists():
        logger.error("El archivo CSV no existe: %s", path)
        raise FileNotFoundError(path)

    users = []

    with path.open(mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            users.append(row)

    logger.info("Se cargaron %d usuarios", len(users))
    return users


def calculate_metrics(users: list[dict]) -> dict:
    total_users = len(users)

    status_counter = Counter(user["status"] for user in users)

    current_year = datetime.now(timezone.utc).year
    average_age = (
        sum(current_year - int(user["birth_year"]) for user in users) / total_users
    )

    metrics = {
        "total_users": total_users,
        "status_distribution": dict(status_counter),
        "average_age": round(average_age, 2),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }

    logger.info("Métricas calculadas correctamente")

    return metrics


def export_metrics_to_json(metrics: dict, path: Path) -> None:
    with path.open(mode="w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2)

    logger.info("Archivo JSON exportado en %s", path)


def main() -> None:
    try:
        users = load_users_from_csv(INPUT_FILE)
        metrics = calculate_metrics(users)
        export_metrics_to_json(metrics, OUTPUT_FILE)

    except Exception as e:
        logger.exception("Error crítico en el proceso: %s", e)


if __name__ == "__main__":
    main()
