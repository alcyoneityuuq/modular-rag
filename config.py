from pathlib import Path
import configparser
import sys

BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))
config = configparser.ConfigParser()
config.read(BASE_DIR / "config.ini", encoding="utf-8")
