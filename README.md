# better-kaggle-secrets

This library adds a default return value to `kaggle_secrets.UserSecretsClient().get_secret()`
to make it behave like `os.getenv()`.

## Installation

To install this library either clone it from GitHub or run

```shell
pip install better-kaggle-secrets@git+https://github.com/marchfra/better-kaggle-secrets
```

## Usage

```python
from better_kaggle_secrets import UserSecretsClient

user_secrets = UserSecrets()
SECRET = user_secrets.get_secret("SECRET", None)
```
