import subprocess
import sys
import time

subprocess.run([sys.executable, "src/api_client.py"], check=True)
consumer = subprocess.Popen([sys.executable, "src/consumer.py"])
time.sleep(2)
subprocess.run([sys.executable, "src/producer.py"], check=True)
consumer.wait()
subprocess.run([sys.executable, "src/validator.py"], check=True)
subprocess.run([sys.executable, "src/cleaner.py"], check=True)
subprocess.run([sys.executable, "src/loader.py"], check=True)
subprocess.run([sys.executable, "src/loader.py"], check=True)
subprocess.run([sys.executable, "src/analysis.py"], check=True)
