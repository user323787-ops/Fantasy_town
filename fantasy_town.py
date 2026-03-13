import random
import time
import json
import os

class Player:
    def __init__(self):
        # Статы
        self.hp, self.max_hp = 150, 150
        self.mp, self.max_mp = 100, 100
        self.gold = 210 
        self.attack = 15
        self.defense = 0
        self.block_mod = 1.0 
        
        # Снаряжение
        self.weapon = "Старый нож"
        self.armor = "Тканевая одежда"
        self.weapon_type = "melee"
        self.has_staff = False
        self.rod_lvl = 1 
        
        # Инвентарь
        self.inventory = {"яблоко": 0, "компот": 0, "пирог": 0, "курица": 0, "мана": 0}
        
        # Прогресс
        self.fish_count = 0
        self.whale_caught = False
        self.achievements = []

    def to_dict(self): return self.__dict__
    def from_dict(self, data):
        for key, value in data.items(): setattr(self, key, value)

    def check_achievements(self):
        if self.fish_count >= 5 and "Мастер карасей" not in self.achievements:
            self.achievements.append("Мастер карасей")
            print("\n🏆 ДОСТИЖЕНИЕ: Мастер карасей!")
        if self.whale_caught and "Убийца китов" not in self.achievements:
            self.achievements.append("Убийца китов")
            self.attack += 50
            print("\n🏆 ДОСТИЖЕНИЕ: Убийца китов! (+50 урона)")
        save_game(self)

def save_game(p):
    try:
        with open("savegame.json", "w", encoding="utf-8") as f:
            json.dump(p.to_dict(), f, ensure_ascii=False)
    except: pass

def load_game(p):
    if os.path.exists("savegame.json"):
        try:
            with open("savegame.json", "r", encoding="utf-8") as f:
                p.from_dict(json.load(f))
            print("💾 Мир загружен!")
        except: pass

def market(p):
    while True:
        print(f"\n--- РЫНОК (Золото: {p.gold}) ---")
        print("1. Торговец посохов | 2. Мечи и щиты | 3. Еда | 4. Удочки | 5. Броня | 0. Уйти")
        m_choice = input("Выбор: ")
        if m_choice == "0": break
        items = {}
        if m_choice == "1":
            items = {"1": {"name": "Посох", "cost": 300, "staff": True, "atk": 20}, 
                     "2": {"name": "Посох леса", "cost": 600, "staff": True, "atk": 40},
                     "3": {"name": "Кристальный посох", "cost": 1100, "staff": True, "atk": 80},
                     "4": {"name": "Эликсир маны", "cost": 50, "type": "m"}}
        elif m_choice == "2":
            items = {"1": {"name": "Клинок", "cost": 100, "atk": 30},
                     "2": {"name": "Меч", "cost": 250, "atk": 55},
                     "3": {"name": "Меч и щит", "cost": 450, "atk": 50, "block": 0.75},
                     "4": {"name": "Факел", "cost": 150, "atk": 35},
                     "5": {"name": "Булава", "cost": 650, "atk": 85},
                     "6": {"name": "Гиганский топор", "cost": 1100, "atk": 140},
                     "7": {"name": "Кинжал павшего бога", "cost": 2500, "atk": 250}}
        elif m_choice == "3":
            items = {"1": {"name": "яблоко", "cost": 20, "heal": 30},
                     "2": {"name": "компот", "cost": 45, "heal": 55},
                     "3": {"name": "пирог", "cost": 90, "heal": 110},
                     "4": {"name": "курица", "cost": 160, "heal": 200}}
        elif m_choice == "4":
            items = {"1": {"name": "Бронзовая удочка", "cost": 250, "rod": 2},
                     "2": {"name": "Серебряная удочка", "cost": 600, "rod": 3},
                     "3": {"name": "Золотая удочка", "cost": 1500, "rod": 4}}
        elif m_choice == "5":
            items = {"1": {"name": "Кожаная броня", "cost": 200, "def": 8},
                     "2": {"name": "Железная броня", "cost": 500, "def": 20},
                     "3": {"name": "Бронзовая броня", "cost": 1000, "def": 40},
                     "4": {"name": "Серебряная броня", "cost": 1800, "def": 65},
                     "5": {"name": "Золотая броня", "cost": 3500, "def": 100}}
        if items:
            for k, v in items.items(): print(f"{k}. {v['name']} - {v['cost']}💰")
            buy = input("Номер (0 - назад): ")
            if buy in items:
                it = items[buy]
                if p.gold >= it['cost']:
                    p.gold -= it['cost']
                    if 'atk' in it: p.attack, p.weapon = it['atk'], it['name']
                    if 'def' in it: p.defense, p.armor = it['def'], it['name']
                    if 'block' in it: p.block_mod = it['block']
                    if 'staff' in it: p.has_staff = True
                    if 'rod' in it: p.rod_lvl = it['rod']
                    if 'heal' in it: p.inventory[it['name']] += 1
                    if it.get('type') == "m": p.inventory["мана"] += 1
                    print(f"✅ Куплено!"); save_game(p)
                else: print("❌ Золото!")

def fishing(p):
    print("\n1. Ближний берег | 2. Болото | 3. Океан")
    loc = input("Где рыбачим? ")
    if loc == "2" and random.random() < 0.35:
        battle(p, random.choice([{"name": "Разбойник", "hp": 130, "atk": 25, "loot": 90}, {"name": "Лягушка", "hp": 220, "atk": 35, "loot": 130}]))
        if p.hp <= 0: return
    elif loc == "3" and random.random() < 0.45:
        battle(p, random.choice([{"name": "Пираты", "hp": 700, "atk": 55, "loot": 1000}, {"name": "Акула", "hp": 500, "atk": 70, "loot": 500}]))
        if p.hp <= 0: return
    
    print("🎣...")
    time.sleep(1)
    # Список: (Название, Цена, Шанс/Вес)
    fishes = [("Карась", 15, 400), ("Рак", 35, 220), ("Тунец", 70, 160), ("Форель", 110, 110), ("Золотой тунец", 900, 35), ("КИТ 🐳", 5000, 12)]
    
    # ИСПРАВЛЕНИЕ: Складываем только веса (f[2]), а не кортежи целиком!
    total = sum(f[2] for f in fishes) 
    roll = random.randint(1, total)
    curr = 0
    for n, pr, w in fishes:
        curr += w
        if roll <= curr:
            print(f"🐟 {n}! +{pr}💰"); p.gold += pr
            if n == "КИТ 🐳": p.whale_caught = True
            p.check_achievements(); return

def battle(p, en):
    e_hp = en['hp']
    while e_hp > 0 and p.hp > 0:
        turn = False
        while not turn:
            print(f"\n❤️ {p.hp}/{p.max_hp} | 👾 {en['name']}: {e_hp}")
            act = input("1. Атака | 2. Магия | 3. Рюкзак: ")
            if act == "1": e_hp -= (p.attack + random.randint(0, 15)); turn = True
            elif act == "2" and p.has_staff:
                m = input("1. Файербол(25) 2. Хил(35) 3. ДОЖДЬ(70) 0. Назад: ")
                if m == "1" and p.mp >= 25: p.mp -= 25; e_hp -= 110; turn = True
                elif m == "2" and p.mp >= 35: p.mp -= 35; p.hp = min(p.max_hp, p.hp + 80); turn = True
                elif m == "3" and p.mp >= 70: p.mp -= 70; e_hp -= 300; turn = True
                elif m == "0": continue
            elif act == "3": use_inv(p); turn = True
        if e_hp > 0:
            p.hp -= int(max(1, (en['atk'] - p.defense) * p.block_mod)); print("💥 Удар врага!")
    if p.hp > 0: print(f"🌟 +{en['loot']}💰"); p.gold += en['loot']; save_game(p)

def use_inv(p):
    food = {"яблоко": 35, "компот": 60, "пирог": 110, "курица": 200}
    print(f"\n🎒 {p.inventory}")
    c = input("Использовать (0-выход): ")
    if c in p.inventory and p.inventory[c] > 0:
        p.inventory[c] -= 1
        if c == "мана": p.mp = min(p.max_mp, p.mp + 70)
        else: p.hp = min(p.max_hp, p.hp + food[c])
        print("✅ Применено")

def hunt(p):
    locs = {"1": [{"name": "Волк", "hp": 150, "atk": 28, "loot": 80}], "2": [{"name": "Голем", "hp": 650, "atk": 50, "loot": 550}], "3": [{"name": "Топливный монстр", "hp": 1600, "atk": 100, "loot": 4500}], "4": [{"name": "Рыцарь", "hp": 380, "atk": 50, "loot": 300}], "5": [{"name": "ГЛАДИАТОР", "hp": 2200, "atk": 110, "loot": 6000}]}
    print("\n1. Лес 2. Пещера 3. Фактория 4. Крепость 5. Арена")
    c = input("Куда: ")
    if c in locs: battle(p, random.choice(locs[c]))

def main():
    p = Player(); load_game(p)
    while p.hp > 0:
        print(f"\n[ {p.weapon} | {p.armor} | HP: {p.hp}/{p.max_hp} | {p.gold}💰 ]")
        act = input("1. Охота | 2. Рыбалка | 3. Рынок | 4. Рюкзак | 0. Выход: ")
        if act == "1": hunt(p)
        elif act == "2": fishing(p)
        elif act == "3": market(p)
        elif act == "4": use_inv(p)
        elif act == "0": save_game(p); break
    if p.hp <= 0: print("\n💀 Конец великой саги... но ты совершил величайший подвиг так что Твое имя останется в веках!")

if __name__ == "__main__": main()

