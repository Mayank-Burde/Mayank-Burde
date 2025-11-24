import os
import shutil
import json
import logging
import time
import requests

class AutomationBot:
    def __init__(self, config_path='config.json'):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        self.logger = logging.getLogger(__name__)

    def monitor_directory(self):
        source_dir = self.config.get('source_dir', '.')
        dest_dir = self.config.get('dest_dir', './processed')
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
        for file in os.listdir(source_dir):
            if file.endswith('.txt'):  # Example: move .txt files
                shutil.move(os.path.join(source_dir, file), os.path.join(dest_dir, file))
                self.logger.info(f"Moved {file} to {dest_dir}")

    def send_http_request(self):
        url = self.config.get('url', 'https://httpbin.org/get')
        try:
            response = requests.get(url)
            self.logger.info(f"HTTP GET to {url}: Status {response.status_code}")
            if response.status_code == 200:
                self.logger.info(f"Response: {response.json()}")
        except Exception as e:
            self.logger.error(f"Error sending request: {e}")

    def run(self):
        while True:
            self.monitor_directory()
            self.send_http_request()
            time.sleep(self.config.get('interval', 60))  # Sleep for interval seconds

if __name__ == "__main__":
    bot = AutomationBot()
    bot.run()