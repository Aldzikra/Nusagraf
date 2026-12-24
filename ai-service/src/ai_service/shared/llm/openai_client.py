import httpx


class OpenAICompatClient:
    def __init__(self, base_url: str, api_key: str, model: str, timeout_seconds: float = 60.0) -> 'None':
            self._base_url = base_url.rstrip("/")
            self._api_key = api_key
            self._model = model
            self._timeout = timeout_seconds
    
    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        messages: list[dict[str, str]] = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        payload = {
            "model": self._model,
            "stream": False,
            "messages": messages
        }

        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        with httpx.Client(timeout=self._timeout) as client:
            res = client.post(
                f"{self._base_url}/chat/completions",
                headers=headers,
                json=payload
            )
            res.raise_for_status()

        data = res.json()
        return data["choices"][0]["message"]["content"]