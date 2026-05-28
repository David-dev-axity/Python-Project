from pathlib import Path
import httpx
import logging
import time
from typing import Any

logger = logging.getLogger(__name__)


class UserAPIClient:
    def __init__(self, base_url: str, timeout: float = 5.0, retries: int = 3):
        self.base_url = base_url
        self.timeout = timeout
        self.retries = retries

        self.client = httpx.Client(
            base_url=self.base_url,
            timeout=httpx.Timeout(timeout),
            http2=True,
        )

    def get_users(self) -> list[dict[str, Any]]:
        for attempt in range(self.retries):
            try:
                logger.info("Intento %d de obtener usuarios", attempt + 1)

                response = self.client.get("/users")
                response.raise_for_status()

                return response.json()

            except (httpx.RequestError, httpx.HTTPStatusError) as e:
                logger.warning("Error HTTP: %s", e)

                if attempt == self.retries - 1:
                    logger.error("Se agotaron los reintentos")
                    raise

                time.sleep(2**attempt)  # backoff exponencial

        return []

    def download_users_stream(self, endpoint: str, output_path: Path) -> None:
        with self.client.stream("GET", endpoint) as response:
            response.raise_for_status()

            with output_path.open("wb") as file:
                for chunk in response.iter_bytes():
                    file.write(chunk)

        logger.info("Archivo descargado correctamente en %s", output_path)

    def close(self) -> None:
        self.client.close()
