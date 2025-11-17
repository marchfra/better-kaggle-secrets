from sys import stderr
from typing import TypeVar

import kaggle_secrets

T = TypeVar("T")


class UserSecretsClient:
    """Wrap UserSecretsClient class to provide added functionality."""

    def __init__(self) -> None:
        self._user_secrets_client = kaggle_secrets.UserSecretsClient()

    def get_secret(
        self,
        key: str,
        default: T = None,
        *,
        verbose: bool = False,
    ) -> str | T:
        """Retrieve a secret by key.

        If the secret is unavailable or an error occurs, return `default` value instead.

        Args:
            key: The name of the secret to retrieve.
            default: The value to return if the secret cannot be retrieved. Defaults to
                None.
            verbose: If True, print additional information on unexpected errors.

        Returns:
            The secret value as a string the `default` value if retrieval fails.

        Example Usage:
            >>> secret_value = UserSecretsClient().get_secret("SECRETSECRET", 42)

        """
        try:
            return self._user_secrets_client.get_secret(key)
        # Expected Error
        except kaggle_secrets.BackendError:
            return default
        # Unexpected Error (maybe special handling?)
        except Exception as e:  # noqa: BLE001
            print(
                "Something other than a BackendError was raised. "
                "This may indicate a problem beyond the variable not existing.",
                file=stderr,
            )
            if verbose:
                print(f"Error details: {e}", file=stderr)
            return default

