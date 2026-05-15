<<<<<<< HEAD
# growth-planet
=======
# 🌟 成长星球 - Growth Planet

一个激励孩子培养阅读习惯的趣味 Streamlit 应用。通过养成可爱的虚拟宠物，让孩子在阅读中获得成就感和乐趣。

## 📖 项目简介

**成长星球**是一个专为儿童设计的习惯养成应用，通过游戏化的方式激励孩子坚持阅读。孩子每完成10分钟阅读，就能获得积分来喂养自己的虚拟宠物，看着宠物从毛球成长为可爱的动物，最终"飞升"获得荣耀勋章。

### 🎯 核心特色

- **🦄 宠物养成系统**：20种可爱动物可选，从毛球到成年的进化过程
- **📚 阅读计时器**：10分钟倒计时，培养专注阅读习惯
- **🎁 惊喜盲盒**：随机掉落道具，增加趣味性
- **🔥 连读奖励**：连续阅读获得额外奖励
- **⚔️ 家务任务**：完成任务获得积分
- **🌲 词语森林**：记录好词好句，积累知识
- **🏅 荣耀勋章墙**：展示所有毕业宠物的成就

## 🛠️ 技术栈

- **后端框架**：Python 3.12 + Streamlit 1.57
- **数据库**：SQLite（本地单文件）
- **前端**：HTML/CSS（渐变色美化）
- **Web服务器**：Nginx（启动页托管）
- **部署环境**：Ubuntu Server（2核2G）

## 📁 项目结构

```
growth-planet/
├── app.py                      # 主应用程序
├── requirements.txt            # Python依赖
├── index.html                  # PWA启动页面
├── manifest.json               # PWA配置
├── nginx-growth-planet.conf    # Nginx配置
├── deploy.sh                   # 部署脚本
├── start.sh                    # 后台启动脚本
├── README.md                   # 项目介绍（本文件）
├── STARTUP.md                  # 启动使用指南
└── .gitignore                  # Git忽略文件
```

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Ubuntu/Debian Linux
- 2GB+ 内存
- 开放端口：80, 8501

### 安装部署

```bash
# 1. 克隆项目
git clone <repository-url>
cd growth-planet

# 2. 安装依赖
pip3 install -r requirements.txt --break-system-packages

# 3. 启动应用
bash start.sh

# 4. 安装Nginx（可选，用于启动页）
sudo apt-get install -y nginx
sudo cp nginx-growth-planet.conf /etc/nginx/sites-available/growth-planet
sudo ln -sf /etc/nginx/sites-available/growth-planet /etc/nginx/sites-enabled/default
sudo systemctl restart nginx
```

### 访问应用

- **启动页**：http://your-server-ip
- **直接访问**：http://your-server-ip:8501

## 🎮 功能详解

### 1. 🦄 宠物中心

**宠物进化系统**：
- **幼年期（0-10分）**：⚪ 毛球形态，紫色渐变背景
- **成年期（11-20分）**：🐶🐱🐰 等可爱动物，粉色渐变背景
- **毕业期（21分+）**：🏅 荣耀勋章，金色渐变背景

**20种可选宠物**：
小狗、小猫、小兔、熊猫、狐狸、小熊、老虎、狮子、青蛙、小猪、独角兽、小龙、恐龙、考拉、浣熊、水獭、刺猬、企鹅、天鹅、火烈鸟

**阅读计时器**：
- 10分钟倒计时
- 实时进度条显示
- 完成后自动获得积分

**惊喜机制**：
- 30%概率掉落道具（宠物口粮、神秘装饰、闪光粉末）
- 周末双倍经验
- 连续3天阅读获得加速药水

**宠物互动**：
- 根据阶段显示不同对话
- 显示宠物心情状态
- 追踪连读天数

### 2. 🎒 我的背包

- 查看收集的所有道具
- 展示荣耀勋章墙
- 显示道具数量和类型

### 3. ⚔️ 冒险看板

- 家长预设家务任务
- 孩子勾选完成
- 领取积分奖励

### 4. 🌲 词语森林

- 记录好词好句
- 每条记录长出一棵树
- 查看历史记录

### 5. ⚙️ 家长后台

- 密码保护（默认：123456）
- 手动调整积分
- 管理任务列表

## 📱 移动端使用

### 添加到主屏幕

**iPad**：
1. Safari打开应用
2. 点击"分享"按钮
3. 选择"添加到主屏幕"
4. 输入"成长星球"

**Android**：
1. Chrome打开应用
2. 点击"⋮"菜单
3. 选择"添加到主屏幕"
4. 输入"成长星球"

## 🔧 配置说明

### 修改家长密码

编辑 `app.py` 第331行：
```python
if password == "123456":  # 改成你的密码
```

### 调整积分规则

编辑 `app.py` 第77-82行：
```python
if points <= 10:
    level = '幼年'
elif points <= 20:
    level = '成年'
else:
    level = '毕业'
```

### 添加更多宠物

编辑 `app.py` 第29-30行和第34-37行。

## 🐛 故障排查

### 应用无法访问
```bash
# 检查应用是否运行
ps aux | grep streamlit

# 查看日志
tail -f /root/growth-planet/app.log

# 重启应用
cd /root/growth-planet && bash start.sh
```

### 端口被占用
```bash
# 检查端口占用
netstat -tulpn | grep 8501

# 停止旧进程
pkill -f "streamlit run app.py"
```

### 数据库错误
```bash
# 删除旧数据库（会丢失数据）
rm growth_planet.db

# 重启应用自动创建新数据库
bash start.sh
```

## 📊 数据库结构

### pet 表
- id: 主键
- name: 宠物名称
- points: 积分
- level: 等级（幼年/成年/毕业）
- last_read_date: 最后阅读日期
- streak: 连读天数
- medals: 勋章记录

### tasks 表
- id: 主键
- task_name: 任务名称
- completed: 完成状态

### words 表
- id: 主键
- content: 词语内容
- created_at: 创建时间

### inventory 表
- id: 主键
- item_name: 物品名称
- item_type: 物品类型
- count: 数量

## 🔐 安全建议

1. **修改默认密码**：家长后台密码应改为强密码
2. **防火墙配置**：只开放必要端口
3. **定期备份**：备份 `growth_planet.db` 数据库文件
4. **HTTPS部署**：生产环境建议配置SSL证书

## 🎨 自定义美化

### 修改主题色

编辑 `app.py` 中的渐变色：
- 幼年期：`#667eea` → `#764ba2`
- 成年期：`#f093fb` → `#f5576c`
- 毕业期：`#ffecd2` → `#fcb69f`

### 修改宠物对话

编辑 `app.py` 第40-44行的 `PET_MESSAGES` 字典。

## 📈 未来优化方向

- [ ] 添加音效和背景音乐
- [ ] 支持多用户/多孩子
- [ ] 数据统计和可视化
- [ ] 家长端独立管理界面
- [ ] 更多游戏化元素（成就系统、排行榜）
- [ ] 导出阅读报告
- [ ] 微信小程序版本

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 👨‍💻 作者

由 Claude (Anthropic) 协助开发

## 🙏 致谢

感谢所有使用和支持"成长星球"的家长和孩子们！

---

**让阅读成为一场有趣的冒险！🌟**
>>>>>>> cab09ae (Initial commit: 成长星球 - 儿童阅读习惯养成应用)
