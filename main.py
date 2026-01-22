from fastapi import FastAPI, Request
import logging
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Determine the directory to load .env from
if getattr(sys, 'frozen', False):
    # Running as executable
    env_dir = os.path.dirname(sys.executable)
else:
    # Running as script
    env_dir = os.path.dirname(os.path.abspath(__file__))

env_path = os.path.join(env_dir, '.env')
print(f"Loading environment variables from: {env_path}")
load_dotenv(env_path)

# 配置日志记录
logging.basicConfig(
    filename='access.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger()
# 强制立即写入日志文件
for handler in logger.handlers:
    handler.flush()

app = FastAPI()

@app.get("/")
async def read_root(request: Request):
    ip = request.client.host
    method = request.method
    path = request.url.path

    # 记录访问日志
    log_message = f"IP: {ip}, Method: {method}, Path: {path}"
    logging.info(log_message)
    # 强制立即写入日志文件
    for handler in logging.getLogger().handlers:
        handler.flush()
    return {"ip": ip}


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv('PORT', 8000))
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=6000,
        log_level="critical",  # ❌ 关闭 info/debug
        access_log=False       # ❌ 关闭访问日志
    )
