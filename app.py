import os
import random
from flask import Flask, render_template_string, request, abort

app = Flask(__name__)

STORE_NAME = "TechHub Elite"

def generate_laptops():
    # ТЕПЕРЬ КЛЮЧИ СОВПАДАЮТ С КАТЕГОРИЯМИ (Исправлено)
    brands_config = {
        "Apple": {
            "models": ["MacBook Air 13", "MacBook Air 15", "MacBook Pro 14", "MacBook Pro 16"],
            "image": "https://avatars.mds.yandex.net/i?id=588b2ed4804176cb1235f67a29a744b0929fbfe1-4897119-images-thumbs&n=13",
            "cpus": ["Apple M1", "Apple M2", "Apple M3", "Apple M3 Pro", "Apple M3 Max"]
        },
        "Acer": {
            "Для учебы": "Aspire 3", "Ультрабуки": "Swift Go", "Игровые": "Nitro 5",
            "image": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?q=80&w=1000&auto=format&fit=crop"
        },
        "Lenovo": {
            "Для учебы": "IdeaPad 3", "Ультрабуки": "Yoga Slim", "Игровые": "Legion 5",
            "image": "https://images.unsplash.com/photo-1611078489935-0cb964de46d6?q=80&w=1000&auto=format&fit=crop"
        },
        "HP": {
            "Для учебы": "Pavilion 15", "Ультрабуки": "Envy 13", "Игровые": "Victus 16",
            "image": "https://images.unsplash.com/photo-1589561084283-930aa7b1ce50?q=80&w=1000&auto=format&fit=crop"
        },
        "ASUS": {
            "Для учебы": "Vivobook 16", "Ультрабуки": "Zenbook S13", "Игровые": "ROG Strix",
            "image": "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?q=80&w=1000&auto=format&fit=crop"
        },
        "MSI": {
            "Для учебы": "Modern 14", "Ультрабуки": "Prestige 13", "Игровые": "Katana GF66",
            "image": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?q=80&w=1000&auto=format&fit=crop"
        }
    }
    
    categories = ["Для учебы", "Ультрабуки", "Игровые"]
    
    db = []
    id_cnt = 1
    
    for brand, config in brands_config.items():
        for i in range(1, 16):
            # ЛОГИКА ДЛЯ APPLE (Полностью отдельно)
            if brand == "Apple":
                cat = "Apple"
                model_base = random.choice(config["models"])
                name = f"{model_base} (Official 2024)"
                price = random.randrange(100000, 180001, 5000)
                cpu = random.choice(config["cpus"])
                gpu = "Apple GPU (8-core/10-core)"
                screen = "14.2' Liquid Retina XDR"
            
            # ЛОГИКА ДЛЯ ОСТАЛЬНЫХ (Acer, ASUS и т.д.)
            else:
                cat = random.choice(categories)
                # config[cat] теперь сработает, так как ключи на русском
                model_name = config[cat]
                name = f"{brand} {model_name} Series v.{i}"
                
                if cat == "Для учебы":
                    price = random.randrange(25000, 50001, 1000)
                    cpu = random.choice(["Intel Core i3-1215U", "AMD Ryzen 3 5300U"])
                    gpu = "Intel UHD Graphics"
                elif cat == "Ультрабуки":
                    price = random.randrange(38000, 64001, 1000)
                    cpu = random.choice(["Intel Core i5-1335U", "AMD Ryzen 5 7530U"])
                    gpu = "Iris Xe Graphics"
                else: # Игровые
                    price = random.randrange(60000, 130001, 5000)
                    cpu = random.choice(["Intel Core i7-12700H", "AMD Ryzen 7 6800H"])
                    gpu = "NVIDIA GeForce RTX 4050"
                
                screen = "15.6' IPS Full HD"

            db.append({
                "id": id_cnt,
                "name": name,
                "brand": brand,
                "category": cat,
                "price": price,
                "cpu": cpu,
                "ram": random.choice(["8GB DDR5", "16GB DDR5", "32GB LPDDR5X"]),
                "ssd": random.choice(["512GB NVMe M.2", "1TB Gen4 SSD"]),
                "gpu": gpu,
                "screen": screen,
                "image": config["image"],
                "description": f"Профессиональный ноутбук {brand} из линейки {cat}. Идеальный выбор для тех, кто ценит производительность и качество сборки. Полная комплектация и гарантия от производителя."
            })
            id_cnt += 1
    return db

LAPTOPS_DB = generate_laptops()

# --- CSS (Дизайн остается прежним, качественным) ---
BASE_CSS = """
:root { --bg: #0d1117; --panel: #161b22; --accent: #58a6ff; --text: #c9d1d9; --white: #ffffff; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height: 1.5; }
header { background: rgba(22, 27, 34, 0.95); backdrop-filter: blur(10px); padding: 15px 5%; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 1000; border-bottom: 1px solid #30363d; }
.logo { font-size: 1.6rem; font-weight: 800; color: var(--white); text-decoration: none; letter-spacing: -1px; }
.logo span { color: var(--accent); }
.search-box input { background: #010409; border: 1px solid #30363d; padding: 10px 20px; border-radius: 8px; color: white; width: 300px; outline: none; transition: 0.3s; }
.search-box input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(88,166,255,0.3); }
.nav-filters { padding: 20px 5%; display: flex; gap: 12px; overflow-x: auto; background: #0d1117; border-bottom: 1px solid #30363d; }
.filter-btn { background: var(--panel); border: 1px solid #30363d; color: var(--text); padding: 8px 18px; border-radius: 20px; text-decoration: none; font-size: 0.9rem; white-space: nowrap; transition: 0.2s; }
.filter-btn:hover, .filter-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 30px; padding: 40px 5%; }
.card { background: var(--panel); border: 1px solid #30363d; border-radius: 12px; overflow: hidden; transition: 0.4s cubic-bezier(0.4, 0, 0.2, 1); text-decoration: none; color: inherit; display: flex; flex-direction: column; }
.card:hover { transform: translateY(-8px); border-color: #8b949e; box-shadow: 0 12px 24px rgba(0,0,0,0.3); }
.card img { width: 100%; height: 200px; object-fit: cover; border-bottom: 1px solid #30363d; }
.card-content { padding: 24px; flex-grow: 1; display: flex; flex-direction: column; }
.price { font-size: 1.6rem; font-weight: 700; color: var(--white); margin: 15px 0; }
.btn-view { margin-top: auto; color: var(--accent); font-weight: 600; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; }
"""

# --- HTML ШАБЛОНЫ ---
CATALOG_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>{{ store_name }} | Магазин ноутбуков</title>
    <style>""" + BASE_CSS + """</style>
</head>
<body>
    <header>
        <a href="/" class="logo">TECH<span>HUB</span> ELITE</a>
        <form class="search-box" action="/">
            <input type="text" name="q" placeholder="Поиск модели или бренда..." value="{{ q }}">
        </form>
    </header>

    <nav class="nav-filters">
        <a href="/" class="filter-btn {% if not current_b %}active{% endif %}">Все товары</a>
        {% for b in ["Apple", "Acer", "ASUS", "HP", "Lenovo", "MSI"] %}
        <a href="/?b={{ b }}" class="filter-btn {% if current_b == b %}active{% endif %}">{{ b }}</a>
        {% endfor %}
    </nav>

    <main class="grid">
        {% for item in items %}
        <a href="/product/{{ item.id }}" class="card">
            <img src="{{ item.image }}" alt="{{ item.name }}">
            <div class="card-content">
                <span style="font-size: 0.75rem; color: var(--accent); font-weight: bold; text-transform: uppercase;">{{ item.category }}</span>
                <h3 style="margin-top: 8px; font-size: 1.25rem; color: var(--white);">{{ item.name }}</h3>
                <p style="font-size: 0.9rem; color: #8b949e; margin-top: 10px;">{{ item.cpu }} / {{ item.ram }}</p>
                <div class="price">{{ "{:,}".format(item.price).replace(',', ' ') }} сом</div>
                <div class="btn-view">Смотреть детали →</div>
            </div>
        </a>
        {% endfor %}
    </main>
</body>
</html>
"""

PRODUCT_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>{{ laptop.name }} | Купить</title>
    <style>
        """ + BASE_CSS + """
        .container { max-width: 1200px; margin: 60px auto; display: grid; grid-template-columns: 1fr 1fr; gap: 60px; padding: 0 40px; }
        .product-img { width: 100%; border-radius: 20px; border: 1px solid #30363d; box-shadow: 0 20px 40px rgba(0,0,0,0.4); }
        .spec-list { margin-top: 30px; background: #010409; padding: 25px; border-radius: 12px; border: 1px solid #30363d; }
        .spec-item { display: flex; justify-content: space-between; padding: 12px 0; border-bottom: 1px solid #21262d; }
        .spec-item:last-child { border: none; }
        .label { color: #8b949e; }
        .value { color: var(--white); font-weight: 500; }
        .buy-btn { background: var(--accent); color: white; padding: 18px; border-radius: 10px; text-decoration: none; display: block; text-align: center; font-size: 1.2rem; font-weight: bold; margin-top: 30px; transition: 0.3s; }
        .buy-btn:hover { opacity: 0.9; transform: scale(1.02); }
    </style>
</head>
<body>
    <header>
        <a href="/" class="logo">TECH<span>HUB</span></a>
        <a href="/" class="filter-btn">← Вернуться в каталог</a>
    </header>

    <div class="container">
        <img src="{{ laptop.image }}" class="product-img">
        <div>
            <span style="color: var(--accent); font-weight: bold;">{{ laptop.brand.upper() }} // {{ laptop.category.upper() }}</span>
            <h1 style="font-size: 2.8rem; color: var(--white); margin: 15px 0; line-height: 1.1;">{{ laptop.name }}</h1>
            <p style="color: #8b949e; font-size: 1.1rem; margin-bottom: 30px;">{{ laptop.description }}</p>
            
            <div class="price" style="font-size: 3.5rem; margin-bottom: 40px;">{{ "{:,}".format(laptop.price).replace(',', ' ') }} <span style="font-size: 1.5rem;">сом</span></div>
            
            <a href="#" class="buy-btn">ДОБАВИТЬ В КОРЗИНУ</a>

            <div class="spec-list">
                <h3 style="margin-bottom: 15px; color: var(--white);">Технические характеристики</h3>
                <div class="spec-item"><span class="label">Процессор</span><span class="value">{{ laptop.cpu }}</span></div>
                <div class="spec-item"><span class="label">Видеокарта</span><span class="value">{{ laptop.gpu }}</span></div>
                <div class="spec-item"><span class="label">Оперативная память</span><span class="value">{{ laptop.ram }}</span></div>
                <div class="spec-item"><span class="label">Накопитель SSD</span><span class="value">{{ laptop.ssd }}</span></div>
                <div class="spec-item"><span class="label">Дисплей</span><span class="value">{{ laptop.screen }}</span></div>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    b = request.args.get('b')
    q = request.args.get('q', '')
    filtered = LAPTOPS_DB
    if b: filtered = [l for l in filtered if l['brand'] == b]
    if q: filtered = [l for l in filtered if q.lower() in l['name'].lower()]
    return render_template_string(CATALOG_HTML, items=filtered, store_name=STORE_NAME, current_b=b, q=q)

@app.route('/product/<int:laptop_id>')
def product_detail(laptop_id):
    laptop = next((l for l in LAPTOPS_DB if l['id'] == laptop_id), None)
    if not laptop: abort(404)
    return render_template_string(PRODUCT_HTML, laptop=laptop)

if __name__ == '__main__':
    app.run(debug=True)
