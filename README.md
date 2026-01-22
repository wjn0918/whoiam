# 获取访问者公网ip

## 当前路径创建.env 

```
PORT=8000
```


## 返回格式

```
{"ip":"127.0.0.1"}
```

## nginx 反向代理

```
server {
    listen 443 ssl;
    server_name ipify.catpd.cn;

    ssl_certificate /etc/letsencrypt/live/catpd.cn/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/catpd.cn/privkey.pem;
    ssl_session_timeout 5m;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES128-GCM-SHA256:HIGH:!aNULL:!MD5:!RC4:!DHE;
    ssl_prefer_server_ciphers on;



    location / {
        proxy_pass http://127.0.0.1:[自定义的端口];
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # docker registry 需要以下配置
        proxy_read_timeout 900;
    }

    gzip on;
    gzip_types text/plain text/css application/javascript application/json image/svg+xml;
}

```

## systemd 配置

vi /etc/systemd/system/whoiam.service

```
[Unit]
Description=WhoIAm
After=network.target

[Service]
Type=simple
ExecStart=程序存放位置
StandardOutput=file:/var/log/whoiam.log
StandardError=file:/var/log/whoiam.log
ExecStop=/bin/kill -TERM $MAINPID
Restart=on-failure
RestartSec=5
User=root
Group=root
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
```