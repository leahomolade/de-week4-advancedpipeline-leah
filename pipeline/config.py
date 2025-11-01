import configparser
import os

class ConfigManager:
    """
    Loads and manages configuration settings from 'pipeline.cfg'.
    """

    def __init__(self, config_file="pipeline.cfg"):
        self.config = configparser.ConfigParser()
        self.config_file = config_file

        # Create default config if it doesn't exist
        if not os.path.exists(self.config_file):
            self._create_default_config()

        self.config.read(self.config_file)

    def _create_default_config(self):
        """Creates a default configuration file."""
        self.config["API"] = {
            "base_url": "https://fakestoreapi.com"
        }

        with open(self.config_file, "w") as f:
            self.config.write(f)

    def get(self, section, key):
        """Fetch a specific configuration value."""
        return self.config.get(section, key)
