import yaml
from pathlib import Path
from typing import Dict, Any

class Config:
    """Configuration loader and manager"""

    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = Path(config_path)
        self.config = self.load_config()

    def load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, 'r') as f:
            config = yaml.safe_load(f)
            if not isinstance(config, dict):
                raise ValueError("Configuration root must be a dictionary")
            self.validate_config(config)
            return config

    def validate_config(self, config: Dict[str, Any]):
        """Validate the loaded configuration dictionary"""
        if 'watch_directory' in config and not isinstance(config['watch_directory'], str):
            raise ValueError("'watch_directory' must be a string")
        if 'organized_directory' in config and not isinstance(config['organized_directory'], str):
            raise ValueError("'organized_directory' must be a string")
        if 'use_ai' in config and not isinstance(config['use_ai'], bool):
            raise ValueError("'use_ai' must be a boolean")
        if 'confidence_threshold' in config and not isinstance(config['confidence_threshold'], (int, float)):
            raise ValueError("'confidence_threshold' must be a number")

        if 'categories' in config:
            if not isinstance(config['categories'], dict):
                raise ValueError("'categories' must be a dictionary")
            for cat, exts in config['categories'].items():
                if not isinstance(cat, str):
                    raise ValueError(f"Category '{cat}' name must be a string")
                if not isinstance(exts, list):
                    raise ValueError(f"Category '{cat}' must have a list of extensions")
                for ext in exts:
                    if not isinstance(ext, str):
                        raise ValueError(f"Extension '{ext}' in category '{cat}' must be a string")

        if 'models' in config and not isinstance(config['models'], dict):
            raise ValueError("'models' must be a dictionary")

    def get(self, key: str, default=None):
        """Get config value with dot notation (e.g., 'models.whisper')"""
        keys = key.split('.')
        value = self.config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default

        return value if value is not None else default

    @property
    def watch_dir(self) -> Path:
        return Path(self.get('watch_directory'))

    @property
    def organized_dir(self) -> Path:
        return Path(self.get('organized_directory'))

    @property
    def use_ai(self) -> bool:
        return self.get('use_ai', True)

    @property
    def confidence_threshold(self) -> float:
        return self.get('confidence_threshold', 0.5)

    @property
    def categories(self) -> Dict[str, list]:
        return self.get('categories', {})
