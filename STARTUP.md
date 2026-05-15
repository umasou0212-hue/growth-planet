# 🚀 成长星球 - 启动使用指南

本文档提供"成长星球"应用的日常启动、维护和优化指南。

## 📋 目录

- [快速启动](#快速启动)
- [日常维护](#日常维护)
- [常用命令](#常用命令)
- [故障排查](#故障排查)
- [数据备份](#数据备份)
- [优化建议](#优化建议)

---

## 🎯 快速启动

### 服务器信息

- **服务器IP**：47.100.175.34
- **SSH登录**：`ssh root@47.100.175.34`
- **密码**：Memect@2022
- **项目路径**：`/root/growth-planet`

### 启动应用

```bash
# 1. SSH登录服务器
ssh root@47.100.175.34

# 2. 进入项目目录
cd /root/growth-planet

# 3. 启动应用（后台运行）
bash start.sh
```

### 访问地址

- **启动页**：http://47.100.175.34
- **直接访问**：http://47.100.175.34:8501

---

## 🔄 日常维护

### 检查应用状态

```bash
# 查看应用是否运行
ps aux | grep streamlit

# 查看实时日志
tail -f /root/growth-planet/app.log

# 查看最近50行日志
tail -50 /root/growth-planet/app.log
```

### 重启应用

```bash
# 方法一：使用启动脚本（推荐）
cd /root/growth-planet
bash start.sh

# 方法二：手动重启
pkill -f "streamlit run app.py"
cd /root/growth-planet
nohup streamlit run app.py --server.port 8501 --server.address 0.0.0.0 > app.log 2>&1 &
```

### 停止应用

```bash
# 停止Streamlit应用
pkill -f "streamlit run app.py"

# 确认已停止
ps aux | grep streamlit
```

---

## 💻 常用命令

### 服务器管理

```bash
# 查看服务器资源使用
htop  # 或 top

# 查看磁盘使用
df -h

# 查看内存使用
free -h

# 查看端口占用
netstat -tulpn | grep 8501
netstat -tulpn | grep 80
```

### 应用管理

```bash
# 查看应用进程
ps aux | grep streamlit

# 查看Nginx状态
systemctl status nginx

# 重启Nginx
systemctl restart nginx

# 查看Nginx日志
tail -f /var/log/nginx/error.log
```

### 数据库管理

```bash
# 查看数据库文件
ls -lh /root/growth-planet/growth_planet.db

# 备份数据库
cp /root/growth-planet/growth_planet.db /root/growth_planet_backup_$(date +%Y%m%d).db

# 查看数据库内容（需要安装sqlite3）
sqlite3 /root/growth-planet/growth_planet.db "SELECT * FROM pet;"
```

---

## 🐛 故障排查

### 问题1：应用无法访问

**症状**：浏览器无法打开应用

**排查步骤**：

```bash
# 1. 检查应用是否运行
ps aux | grep streamlit

# 2. 如果没有运行，启动应用
cd /root/growth-planet && bash start.sh

# 3. 检查日志是否有错误
tail -50 /root/growth-planet/app.log

# 4. 检查端口是否开放
netstat -tulpn | grep 8501

# 5. 检查防火墙（阿里云安全组）
# 登录阿里云控制台检查8501端口是否开放
```

### 问题2：应用崩溃或报错

**症状**：应用突然停止或显示错误

**解决方案**：

```bash
# 1. 查看错误日志
tail -100 /root/growth-planet/app.log

# 2. 如果是数据库错误，备份并重建
cp /root/growth-planet/growth_planet.db /root/growth_planet_backup.db
rm /root/growth-planet/growth_planet.db
bash start.sh

# 3. 如果是依赖问题，重新安装
cd /root/growth-planet
pip3 install -r requirements.txt --break-system-packages
bash start.sh
```

### 问题3：计时器不动

**症状**：阅读计时器显示但不倒计时

**解决方案**：

```bash
# 刷新浏览器页面
# Streamlit会自动检测文件变化并重新加载
```

### 问题4：端口被占用

**症状**：启动时提示端口已被使用

**解决方案**：

```bash
# 1. 查找占用端口的进程
netstat -tulpn | grep 8501

# 2. 停止旧进程
pkill -f "streamlit run app.py"

# 3. 重新启动
bash start.sh
```

### 问题5：服务器重启后应用未自动启动

**解决方案**：

```bash
# 手动启动应用
cd /root/growth-planet && bash start.sh

# 或设置开机自启（可选）
# 创建systemd服务文件
sudo nano /etc/systemd/system/growth-planet.service

# 添加以下内容：
[Unit]
Description=Growth Planet Streamlit App
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/growth-planet
ExecStart=/usr/bin/streamlit run app.py --server.port 8501 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target

# 启用服务
sudo systemctl enable growth-planet
sudo systemctl start growth-planet
```

---

## 💾 数据备份

### 手动备份

```bash
# 备份数据库
cp /root/growth-planet/growth_planet.db /root/backup/growth_planet_$(date +%Y%m%d_%H%M%S).db

# 备份整个项目
tar -czf /root/backup/growth-planet_$(date +%Y%m%d).tar.gz /root/growth-planet
```

### 自动备份（可选）

```bash
# 创建备份脚本
nano /root/backup_growth_planet.sh

# 添加以下内容：
#!/bin/bash
BACKUP_DIR="/root/backup"
mkdir -p $BACKUP_DIR
cp /root/growth-planet/growth_planet.db $BACKUP_DIR/growth_planet_$(date +%Y%m%d).db
# 保留最近7天的备份
find $BACKUP_DIR -name "growth_planet_*.db" -mtime +7 -delete

# 设置执行权限
chmod +x /root/backup_growth_planet.sh

# 添加到crontab（每天凌晨2点备份）
crontab -e
# 添加：0 2 * * * /root/backup_growth_planet.sh
```

### 恢复数据

```bash
# 停止应用
pkill -f "streamlit run app.py"

# 恢复数据库
cp /root/backup/growth_planet_20260514.db /root/growth-planet/growth_planet.db

# 重启应用
cd /root/growth-planet && bash start.sh
```

---

## ⚡ 优化建议

### 性能优化

1. **定期清理日志**
```bash
# 清空日志文件
> /root/growth-planet/app.log

# 或只保留最近1000行
tail -1000 /root/growth-planet/app.log > /tmp/app.log
mv /tmp/app.log /root/growth-planet/app.log
```

2. **监控资源使用**
```bash
# 安装监控工具
apt-get install htop

# 实时监控
htop
```

3. **优化数据库**
```bash
# SQLite数据库优化（定期执行）
sqlite3 /root/growth-planet/growth_planet.db "VACUUM;"
```

### 功能优化

1. **修改家长密码**
   - 编辑 `/root/growth-planet/app.py`
   - 找到第331行：`if password == "123456":`
   - 改成强密码

2. **调整积分规则**
   - 编辑 `/root/growth-planet/app.py`
   - 修改第77-82行的积分阈值

3. **添加更多宠物**
   - 编辑 `/root/growth-planet/app.py`
   - 修改第29-30行的宠物列表
   - 修改第34-37行的宠物图标映射

### 安全优化

1. **配置HTTPS（推荐）**
```bash
# 安装certbot
apt-get install certbot python3-certbot-nginx

# 获取SSL证书（需要域名）
certbot --nginx -d yourdomain.com
```

2. **限制访问IP（可选）**
```bash
# 编辑Nginx配置
nano /etc/nginx/sites-available/growth-planet

# 添加IP白名单
allow 192.168.1.0/24;
deny all;

# 重启Nginx
systemctl restart nginx
```

3. **定期更新系统**
```bash
apt-get update
apt-get upgrade
```

---

## 📞 快速参考

### 关键文件路径

| 文件 | 路径 |
|------|------|
| 主程序 | `/root/growth-planet/app.py` |
| 数据库 | `/root/growth-planet/growth_planet.db` |
| 日志文件 | `/root/growth-planet/app.log` |
| Nginx配置 | `/etc/nginx/sites-available/growth-planet` |

### 关键命令

| 操作 | 命令 |
|------|------|
| 启动应用 | `cd /root/growth-planet && bash start.sh` |
| 停止应用 | `pkill -f "streamlit run app.py"` |
| 查看日志 | `tail -f /root/growth-planet/app.log` |
| 备份数据 | `cp /root/growth-planet/growth_planet.db /root/backup/` |
| 重启Nginx | `systemctl restart nginx` |

### 访问地址

| 入口 | URL |
|------|-----|
| 启动页 | http://47.100.175.34 |
| 直接访问 | http://47.100.175.34:8501 |

---

## 🆘 紧急联系

如遇到无法解决的问题：

1. 查看日志：`tail -100 /root/growth-planet/app.log`
2. 重启应用：`cd /root/growth-planet && bash start.sh`
3. 检查服务器状态：`htop` 和 `df -h`
4. 恢复备份数据

---

**祝使用愉快！🌟**

*最后更新：2026-05-14*
