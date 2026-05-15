import streamlit as st
import sqlite3
import time
import random
from datetime import datetime, date

# 数据库初始化
def init_db():
    conn = sqlite3.connect('growth_planet.db', check_same_thread=False)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS pet
                 (id INTEGER PRIMARY KEY, name TEXT, points INTEGER, level TEXT,
                  last_read_date TEXT, streak INTEGER DEFAULT 0, medals TEXT DEFAULT '')''')
    c.execute('''CREATE TABLE IF NOT EXISTS tasks
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, task_name TEXT, completed INTEGER DEFAULT 0)''')
    c.execute('''CREATE TABLE IF NOT EXISTS words
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT, created_at TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS inventory
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, item_name TEXT, item_type TEXT, count INTEGER DEFAULT 1)''')
    c.execute("SELECT COUNT(*) FROM pet")
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO pet (id, name, points, level, last_read_date, streak) VALUES (1, '🐶 小狗', 0, '幼年', '', 0)")
    conn.commit()
    return conn

conn = init_db()

# 宠物列表（去掉emoji，只保留名字）
PETS = ['小狗', '小猫', '小兔', '熊猫', '狐狸', '小熊', '老虎', '狮子', '青蛙', '小猪',
        '独角兽', '小龙', '恐龙', '考拉', '浣熊', '水獭', '刺猬', '企鹅', '天鹅', '火烈鸟']

# 宠物形态映射
PET_FORMS = {
    '幼年': '⚪',  # 毛球
    '成年': {'小狗': '🐶', '小猫': '🐱', '小兔': '🐰', '熊猫': '🐼', '狐狸': '🦊',
            '小熊': '🐻', '老虎': '🐯', '狮子': '🦁', '青蛙': '🐸', '小猪': '🐷',
            '独角兽': '🦄', '小龙': '🐉', '恐龙': '🦖', '考拉': '🐨', '浣熊': '🦝',
            '水獭': '🦦', '刺猬': '🦔', '企鹅': '🐧', '天鹅': '🦢', '火烈鸟': '🦩'},
    '毕业': '🏅'
}

# 宠物反馈语录
PET_MESSAGES = {
    '幼年': ['我还是个小毛球，多读书我就能长大啦！', '感觉身体暖暖的，是你读书给我的能量吗？', '我好想快点长出手脚呀！'],
    '成年': ['哇，听了你读的知识，我觉得我变聪明了！', '今天学到了好多新东西！', '和你一起成长真开心！'],
    '毕业': ['谢谢你陪我成长，我要飞升啦！', '我会永远记得和你一起的时光！', '我毕业了，但我们的故事还在继续！']
}

# 检查是否双倍经验日
def is_double_xp_day():
    today = datetime.now()
    return today.weekday() >= 5  # 周六日

# 获取宠物
def get_pet():
    c = conn.cursor()
    c.execute("SELECT name, points, level, last_read_date, streak, medals FROM pet WHERE id=1")
    return c.fetchone()

# 更新宠物
def update_pet(points, update_streak=False):
    c = conn.cursor()
    pet_data = get_pet()
    streak = pet_data[4]

    if update_streak:
        today = date.today().isoformat()
        last_date = pet_data[3]
        if last_date:
            from datetime import timedelta
            last = date.fromisoformat(last_date)
            if (date.today() - last).days == 1:
                streak += 1
            elif (date.today() - last).days > 1:
                streak = 1
        else:
            streak = 1
        c.execute("UPDATE pet SET last_read_date=? WHERE id=1", (today,))

    if points <= 10:
        level = '幼年'
    elif points <= 20:
        level = '成年'
    else:
        level = '毕业'

    c.execute("UPDATE pet SET points=?, level=?, streak=? WHERE id=1", (points, level, streak))
    conn.commit()
    return level, streak

# 添加物品到背包
def add_item(item_name, item_type):
    c = conn.cursor()
    c.execute("SELECT count FROM inventory WHERE item_name=?", (item_name,))
    result = c.fetchone()
    if result:
        c.execute("UPDATE inventory SET count=count+1 WHERE item_name=?", (item_name,))
    else:
        c.execute("INSERT INTO inventory (item_name, item_type, count) VALUES (?, ?, 1)", (item_name, item_type))
    conn.commit()

# 获取背包
def get_inventory():
    c = conn.cursor()
    c.execute("SELECT item_name, item_type, count FROM inventory")
    return c.fetchall()

# 页面配置
st.set_page_config(page_title="成长星球", page_icon="🌟", layout="wide")

# 侧边栏
st.sidebar.title("🌟 成长星球")
page = st.sidebar.radio("选择功能", ["🦄 宠物中心", "🎒 我的背包", "⚔️ 冒险看板", "🌲 词语森林", "⚙️ 家长后台"])

# 🦄 宠物中心
if page == "🦄 宠物中心":
    st.title("🦄 宠物中心")

    pet_name, points, level, last_read, streak, medals = get_pet()

    # 显示宠物形态（美化版）
    if level == '幼年':
        pet_display = PET_FORMS['幼年']
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    padding: 40px; border-radius: 20px; text-align: center;
                    box-shadow: 0 10px 30px rgba(0,0,0,0.3);'>
            <div style='font-size: 150px; animation: pulse 2s infinite;'>{pet_display}</div>
            <h2 style='color: white; margin-top: 20px;'>✨ 毛球宝宝 - {pet_name} ✨</h2>
            <p style='color: #ffd700; font-size: 18px;'>正在成长中...</p>
        </div>
        """, unsafe_allow_html=True)
    elif level == '成年':
        pet_display = PET_FORMS['成年'].get(pet_name, '🐾')
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                    padding: 40px; border-radius: 20px; text-align: center;
                    box-shadow: 0 10px 30px rgba(0,0,0,0.3);'>
            <div style='font-size: 150px;'>{pet_display}</div>
            <h2 style='color: white; margin-top: 20px;'>🌟 {pet_name} 🌟</h2>
            <p style='color: #fff59d; font-size: 18px;'>健康成长中！</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        pet_display = PET_FORMS['毕业']
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
                    padding: 40px; border-radius: 20px; text-align: center;
                    box-shadow: 0 10px 30px rgba(0,0,0,0.3);'>
            <div style='font-size: 150px;'>✨{pet_display}✨</div>
            <h2 style='color: #d84315; margin-top: 20px;'>🎊 {pet_name} 的荣耀勋章 🎊</h2>
            <p style='color: #ff6f00; font-size: 18px;'>恭喜毕业！</p>
        </div>
        """, unsafe_allow_html=True)

    # 宠物状态
    col1, col2, col3 = st.columns(3)
    col1.metric("💫 积分", points)
    col2.metric("🔥 连读天数", streak)
    col3.metric("⭐ 等级", level)

    # 宠物心情
    if last_read:
        days_since = (date.today() - date.fromisoformat(last_read)).days
        if days_since == 0:
            mood = "😊 精神饱满"
        elif days_since == 1:
            mood = "😐 还好"
        else:
            mood = "😢 没精打采（好久没读书了...）"
    else:
        mood = "😢 没精打采（好久没读书了...）"

    st.info(f"宠物状态：{mood}")

    # 宠物说话
    message = random.choice(PET_MESSAGES[level])
    st.success(f"💬 {pet_name}：{message}")

    st.markdown("---")

    # 双倍经验提示
    if is_double_xp_day():
        st.warning("🎉 今天是周末！阅读积分翻倍！")

    if level == '毕业':
        st.balloons()
        st.success(f"🎉 {pet_name} 飞升成功！获得荣耀勋章！")

        # 保存勋章
        c = conn.cursor()
        current_medals = medals if medals else ""
        new_medal = f"{pet_name}🏅"
        if new_medal not in current_medals:
            updated_medals = current_medals + new_medal + " "
            c.execute("UPDATE pet SET medals=? WHERE id=1", (updated_medals,))
            conn.commit()

        st.write("### 选择下一个宠物领养：")
        new_pet = st.selectbox("选择新宠物", PETS)
        if st.button("🌟 领养新宠物"):
            c.execute("UPDATE pet SET name=?, points=0, level='幼年', streak=0 WHERE id=1", (new_pet,))
            conn.commit()
            st.balloons()
            st.rerun()
    else:
        st.subheader("📚 10分钟阅读计时器")

        if 'timer_running' not in st.session_state:
            st.session_state.timer_running = False
            st.session_state.start_time = None

        if st.button("🚀 开始阅读" if not st.session_state.timer_running else "⏸️ 停止阅读", use_container_width=True):
            st.session_state.timer_running = not st.session_state.timer_running
            if st.session_state.timer_running:
                st.session_state.start_time = time.time()

        if st.session_state.timer_running:
            elapsed = int(time.time() - st.session_state.start_time)
            remaining = max(0, 600 - elapsed)
            mins, secs = divmod(remaining, 60)

            progress = elapsed / 600
            st.progress(min(progress, 1.0))
            st.markdown(f"<h2 style='text-align: center;'>⏰ {mins:02d}:{secs:02d}</h2>", unsafe_allow_html=True)

            if remaining > 0:
                time.sleep(1)
                st.rerun()

            if remaining == 0:
                st.session_state.timer_running = False
                old_level = level

                # 基础积分
                base_points = 1
                if is_double_xp_day():
                    base_points = 2

                new_points = points + base_points
                new_level, new_streak = update_pet(new_points, update_streak=True)

                st.success(f"✅ 太棒了！完成10分钟阅读，获得{base_points}积分！")

                # 随机掉落
                if random.random() < 0.3:  # 30%概率
                    items = ['🍖 宠物口粮', '🎀 神秘装饰', '✨ 闪光粉末']
                    dropped = random.choice(items)
                    add_item(dropped, '道具')
                    st.success(f"🎁 惊喜！获得了 {dropped}！")

                # 连读奖励
                if new_streak >= 3 and new_streak % 3 == 0:
                    add_item('⚡ 加速药水', '药水')
                    st.success(f"🔥 连续{new_streak}天阅读！获得 ⚡ 加速药水！")

                # 升级提示
                if old_level != new_level:
                    st.balloons()
                    if new_level == '成年':
                        st.success(f"🎉 {pet_name} 长出了手脚，进化成可爱的样子啦！")
                    elif new_level == '毕业':
                        st.success(f"🎉 {pet_name} 准备飞升了！")

                time.sleep(2)
                st.rerun()

# 🎒 我的背包
elif page == "🎒 我的背包":
    st.title("🎒 我的背包")

    pet_name, points, level, last_read, streak, medals = get_pet()

    # 显示勋章墙
    if medals:
        st.subheader("🏅 荣耀勋章墙")
        st.markdown(f"<h2 style='text-align: center;'>{medals}</h2>", unsafe_allow_html=True)
        st.markdown("---")

    # 显示背包物品
    st.subheader("🎁 我的物品")
    inventory = get_inventory()

    if inventory:
        for item_name, item_type, count in inventory:
            col1, col2 = st.columns([3, 1])
            col1.write(f"{item_name} x{count}")
            col2.write(f"类型: {item_type}")
    else:
        st.info("背包空空的，多读书获得惊喜道具吧！")

# ⚔️ 冒险看板
elif page == "⚔️ 冒险看板":
    st.title("⚔️ 冒险看板")

    c = conn.cursor()
    c.execute("SELECT id, task_name, completed FROM tasks")
    tasks = c.fetchall()

    if tasks:
        for task_id, task_name, completed in tasks:
            col1, col2 = st.columns([4, 1])
            with col1:
                is_completed = st.checkbox(task_name, value=bool(completed), key=f"task_{task_id}")
                if is_completed != bool(completed):
                    c.execute("UPDATE tasks SET completed=? WHERE id=?", (int(is_completed), task_id))
                    conn.commit()
            with col2:
                if is_completed and st.button("领取", key=f"claim_{task_id}"):
                    pet_name, points, level, _, _, _ = get_pet()
                    update_pet(points + 1)
                    c.execute("DELETE FROM tasks WHERE id=?", (task_id,))
                    conn.commit()
                    st.success("🎁 获得1积分！")
                    time.sleep(1)
                    st.rerun()
    else:
        st.info("暂无任务，请在家长后台添加任务")

# 🌲 词语森林
elif page == "🌲 词语森林":
    st.title("🌲 词语森林")

    word_input = st.text_area("今天学到的好词好句：", height=100)
    if st.button("🌱 种下一棵树", use_container_width=True):
        if word_input.strip():
            c = conn.cursor()
            c.execute("INSERT INTO words (content, created_at) VALUES (?, ?)",
                     (word_input, datetime.now().strftime("%Y-%m-%d %H:%M")))
            conn.commit()
            st.success("🌳 太棒了！森林里长出了一棵新树！")
            time.sleep(1)
            st.rerun()

    st.markdown("---")
    st.subheader("🌲 我的森林")

    c = conn.cursor()
    c.execute("SELECT content, created_at FROM words ORDER BY id DESC")
    words = c.fetchall()

    if words:
        tree_count = len(words)
        st.markdown(f"<h1 style='text-align: center;'>{'🌳' * min(tree_count, 10)}</h1>", unsafe_allow_html=True)
        st.write(f"共有 {tree_count} 棵树")

        with st.expander("📖 查看所有记录"):
            for content, created_at in words:
                st.write(f"**{created_at}**")
                st.write(content)
                st.markdown("---")

# ⚙️ 家长后台
elif page == "⚙️ 家长后台":
    st.title("⚙️ 家长后台")

    password = st.text_input("请输入密码", type="password")

    if password == "123456":
        st.success("✅ 验证成功")

        st.subheader("修改积分")
        pet_name, points, level, _, streak, _ = get_pet()
        new_points = st.number_input("当前积分", value=points, min_value=0)
        if st.button("保存积分"):
            update_pet(new_points)
            st.success("保存成功！")
            time.sleep(1)
            st.rerun()

        st.markdown("---")
        st.subheader("任务管理")

        new_task = st.text_input("添加新任务")
        if st.button("添加"):
            if new_task.strip():
                c = conn.cursor()
                c.execute("INSERT INTO tasks (task_name) VALUES (?)", (new_task,))
                conn.commit()
                st.success("任务添加成功！")
                time.sleep(1)
                st.rerun()

        st.markdown("---")
        c = conn.cursor()
        c.execute("SELECT id, task_name FROM tasks")
        tasks = c.fetchall()
        if tasks:
            st.write("现有任务：")
            for task_id, task_name in tasks:
                col1, col2 = st.columns([4, 1])
                col1.write(task_name)
                if col2.button("删除", key=f"del_{task_id}"):
                    c.execute("DELETE FROM tasks WHERE id=?", (task_id,))
                    conn.commit()
                    st.rerun()
    elif password:
        st.error("密码错误")
